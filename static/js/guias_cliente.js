// JS para página de guias/eventos do cliente

function cardGuiaEvento(a) {
    const img = a.imagem_principal ? a.imagem_principal : '/static/images/image.png';
    const avatar = a.foto_publicado_por && a.foto_publicado_por.trim() !== '' ? a.foto_publicado_por : '/static/images/avatar.png';
    const nomeUsuario = a.publicado_por && a.publicado_por.trim() !== '' ? a.publicado_por : 'Usuário Anônimo';
    const titulo = a.titulo || a.nome || 'Evento';
    const cidade = a.local || a.localidade ? `<small class="text-muted"><i class='fas fa-map-marker-alt'></i> ${a.local || a.localidade}</small>` : '';
    const dataEvento = a.data_evento ? `<small class='text-muted ms-2'><i class='fas fa-calendar-alt'></i> ${new Date(a.data_evento).toLocaleDateString('pt-BR')}</small>` : '';
    const nota = (a.nota !== null && a.nota !== undefined) ? `<span class='badge bg-success'><i class='fas fa-star'></i> ${parseFloat(a.nota).toFixed(1)}</span>` : '';
    const beneficios = Array.isArray(a.beneficios) ? a.beneficios.slice(0,4).map(b => `<span class='badge rounded-pill text-bg-light border me-1'>${b}</span>`).join('') : '';
    const link = a.link_contato || '#';
    return `
    <div class='col-md-4 mb-4'>
        <div class='card h-100 shadow-sm border-success'>
            <img src='${img}' class='card-img-top' alt='${titulo}' style='object-fit:cover; height:220px;'>
            <div class='card-body d-flex flex-column'>
                <div class='d-flex justify-content-between align-items-start'>
                    <h5 class='card-title mb-1 text-success fw-bold'>${titulo}</h5>
                    ${nota}
                </div>
                <div class='d-flex align-items-center mb-2'>
                    <img src='${avatar}' alt='Avatar' class='rounded-circle me-2' style='width:32px;height:32px;object-fit:cover;'>
                    <span class='fw-bold'>${nomeUsuario}</span>
                </div>
                <div>${cidade} ${dataEvento}</div>
                <p class='card-text mt-2'>${a.descricao || ''}</p>
                <div class='mb-2'>${beneficios}</div>
                <div class='mt-auto d-flex justify-content-between align-items-center'>
                    <strong class='text-success fs-5'>${a.preco !== undefined && a.preco !== null ? ('R$ ' + parseFloat(a.preco).toFixed(2)) : ''}</strong>
                    <a class='btn btn-outline-success me-1' href='${link}' target='_blank'>Contato</a>
                    <button class='btn btn-warning btnVerOferta' data-id='${a.id}'>Ver oferta</button>
                </div>
            </div>
        </div>
    </div>`;
}

async function carregarGuiasEventos() {
    const lista = document.getElementById('listaGuiasEventos');
    if (!lista) return;
    lista.innerHTML = '<div class="text-center text-muted">Carregando...</div>';
    try {
        const resp = await fetch('/api/v1/anuncios/guias');
        const arr = await resp.json();
        if (!Array.isArray(arr) || arr.length === 0) {
            lista.innerHTML = '<div class="alert alert-info">Nenhum evento ou guia encontrado.</div>';
            return;
        }
        lista.innerHTML = arr.map(cardGuiaEvento).join('');
    } catch {
        lista.innerHTML = '<div class="alert alert-danger">Erro ao carregar eventos/gias.</div>';
    }
}

document.addEventListener('DOMContentLoaded', carregarGuiasEventos);
