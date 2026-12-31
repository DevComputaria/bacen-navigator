// A agenda abrange todos os anos, independentemente do filtro de normativas.
(async function loadCommunications() {
    const get = id => document.getElementById(id);
    const status = get('agenda-status');
    const dialog = get('manuals');
    const open = get('open-manuals');
    const alert = get('change-alert');
    const changes = get('manuals-changes');
    const format = iso => iso.split('-').reverse().join('/');
    const element = (tag, text) => {
        const node = document.createElement(tag);
        node.textContent = text;
        return node;
    };
    function sourceLink(label, href) {
        const url = new URL(href);
        if (url.protocol !== 'https:' || !['www.bcb.gov.br', 'bcb.gov.br'].includes(url.host)) {
            throw new Error('Origem de documento inválida');
        }
        const a = element('a', label);
        a.href = url.href;
        a.rel = 'noopener noreferrer';
        a.target = '_blank';
        return a;
    }

    function renderAgenda(data) {
        const today = new Intl.DateTimeFormat('sv-SE', { timeZone: 'America/Sao_Paulo' }).format(new Date());
        const upcoming = data.notices.filter(item => item.date && item.date >= today)
            .sort((a, b) => a.date.localeCompare(b.date));
        status.textContent = (upcoming.length ? 'Todos os anos' : 'Nenhum prazo futuro publicado') +
            ` · Verificação em ${format(data.date)}`;
        const list = get('agenda-items');
        list.replaceChildren();
        for (const item of upcoming) {
            const row = document.createElement('li');
            const date = element('time', format(item.date));
            date.dateTime = item.date;
            const description = document.createElement('div');
            const link = sourceLink(item.name, item.url);
            if (item.reference) link.title = item.reference;
            description.append(element('small', [item.kind, item.version].filter(Boolean).join(' · ')), link);
            row.append(date, description);
            list.appendChild(row);
        }
    }

    try {
        const response = await fetch('./communications.json', { cache: 'no-store' });
        if (!response.ok) throw new Error('Captura indisponível');
        const data = await response.json();
        const groups = new Map();
        for (const doc of data.documents) {
            if (!groups.has(doc.group)) {
                const group = document.createElement('details');
                group.open = groups.size === 0;
                group.append(element('summary', doc.group));
                get('manuals-groups').appendChild(group);
                groups.set(doc.group, group);
            }
            groups.get(doc.group).appendChild(sourceLink(doc.name, doc.url));
        }
        get('manuals-date').textContent = `Verificação em ${format(data.date)} · Links oficiais do BCB`;
        if (data.lastChange) {
            const label = `Alterações detectadas em ${format(data.lastChange.date)}`;
            changes.hidden = false;
            changes.querySelector('summary').textContent = label;
            for (const item of data.lastChange.items) {
                const context = item.group || item.reference || item.kind;
                const detail = [item.action, context, item.name, item.date && format(item.date)]
                    .filter(Boolean).join(' · ');
                const row = element('li', detail);
                row.appendChild(sourceLink(' Abrir fonte ↗', item.url));
                changes.querySelector('ul').appendChild(row);
            }
            alert.textContent = `${label} · Ver mudanças nos manuais e avisos`;
            alert.hidden = false;
            alert.onclick = () => {
                changes.open = true;
                dialog.showModal();
                dialog.querySelector('.manual-body').scrollTop = 0;
            };
        }
        open.textContent = `Manuais e documentos (${data.documents.length})`;
        open.disabled = false;
        open.onclick = () => dialog.showModal();
        renderAgenda(data);
        document.addEventListener('visibilitychange', () => {
            if (!document.hidden) renderAgenda(data);
        });
    } catch (error) {
        status.textContent = 'Não foi possível carregar os manuais e avisos. Consulte a fonte no BCB.';
        console.warn(error);
    }
})();
