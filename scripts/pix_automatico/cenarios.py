"""Oráculo local para casos isolados do PRD. Não autoriza transações."""
from datetime import time
import re


def segundos(duracao):
    match = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", duracao)
    if not match or duracao == "PT":
        raise ValueError(duracao)
    h, m, s = map(int, match.groups("0"))
    return h * 3600 + m * 60 + s


def avaliar(requisito, caso):
    if requisito == "PRD-AUT-001":
        valor, limite = caso["instruido"], caso["autorizado"]
        rejeitar = {"fixo": valor != limite, "variavel": valor > limite}[caso["tipo"]]
        return "rejeitar_por_valor" if rejeitar else "seguir_demais_validacoes"
    if requisito == "PRD-AUT-002":
        if not caso["elegivel"]:
            return "fora_do_recorte"
        if segundos(caso["tempo_ate_agendamento"]) > 7200:
            return "registrar_atraso"
        if "tempo_ate_resposta" in caso and segundos(caso["tempo_ate_resposta"]) > 7200:
            return "resposta_atrasada"
        return "dentro_do_prazo"
    if requisito == "PRD-AUT-003":
        if not caso["previa"]:
            return "impedir_inicio"
        periodos = {"semanal", "mensal", "trimestral", "semestral", "anual"}
        return "seguir" if caso["periodo"] in periodos else "periodo_invalido"
    if requisito == "PRD-AUT-004":
        motivo = caso["impedimento"]
        if motivo == "data_incompativel":
            return "seguir" if caso["ressalva"] else "RJCT"
        if motivo == "descumprimento_art5":
            return "RJCT" if caso["redacao_validada"] else "revisar"
        if motivo in {"recebedor_divergente", "sem_autorizacao_vigente", "outra_divergencia_impeditiva"}:
            return "RJCT"
    if requisito == "PRD-AUT-005":
        evento = caso["evento"]
        if evento in {"saldo_insuficiente", "limite_insuficiente", "falha_operacional"}:
            return "notificar_e_retentar"
        if evento == "ultima_sem_liquidacao":
            return "notificar"
        inicio, fim = {"envio_inicial": (0, 8), "tentativa_adicional_obrigatoria": (18, 21)}[evento]
        dentro = time(inicio) <= time.fromisoformat(caso["hora"]) <= time(fim)
        return "na_janela" if dentro else "fora_da_janela"
    if requisito == "PRD-AUT-006":
        limite = {"cliente": time(23, 59), "psp_recebedor": time(22)}[caso["origem"]]
        return "cancelar" if time.fromisoformat(caso["hora"]) <= limite else "fora_do_prazo"
    if requisito == "PRD-AUT-007":
        tardia = caso["origem"] == "psp_recebedor" and time.fromisoformat(caso["hora"]) >= time(22)
        return "cancelar" if caso["dias_apos_D"] > int(tardia) else "fora_do_recorte"
    if requisito == "PRD-AUT-008":
        if caso["papel"] == "pagador":
            return ["autorizacoes", "agendamentos"]
        if caso["papel"] == "recebedor":
            return ["permissoes", "instrucoes"] if caso["detem_conta"] else "revisar_aplicabilidade"
    if requisito == "PRD-AUT-009":
        return "seguir" if caso["forma"] == "AUTO" else "impedir_envio"
    raise ValueError((requisito, caso))
