// JS para filtros dinâmicos e layout profissional dos cards
// Este script pode ser incluído junto ao anuncios_central.js

function aplicarFiltrosDashboard() {
    const tipoFiltro = Array.from(document.getElementById('filtroTipoDashboard')?.selectedOptions || []).map(opt => opt.value);
    const localidadeFiltro = document.getElementById('localidadeFiltro')?.value?.toLowerCase() || '';
    const precoMin = parseFloat(document.getElementById('precoMin')?.value || 0);
    const precoMax = parseFloat(document.getElementById('precoMax')?.value || Infinity);
    // Filtragem será aplicada no renderDashboardCliente
    window.dashboardFiltro = { tipoFiltro, localidadeFiltro, precoMin, precoMax };
    // Re-renderizar após filtro
    fetchTodosAnuncios().then(anunciosPorCategoria => {
        renderDashboardCliente(anunciosPorCategoria, window.dashboardFiltro);
    });
}

// Adaptação do renderDashboardCliente para aceitar filtros
function renderDashboardCliente(anunciosPorCategoria, filtro = {}) {
    const container = document.getElementById('dashboardAnuncios');
    if (!container) return;
    container.innerHTML = '';
    for (const [categoria, anuncios] of Object.entries(anunciosPorCategoria)) {
        let titulo = '';
        if (categoria === 'hospedagem') titulo = 'Hospedagens';
        else if (categoria === 'frotista') titulo = 'Frotistas';
        else if (categoria === 'guia') titulo = 'Agências/Guias';
        else if (categoria === 'passeio') titulo = 'Passeios';
        else if (categoria === 'viagem') titulo = 'Viagens';
        // Filtros
        let filtrados = anuncios;
        if (filtro.tipoFiltro && filtro.tipoFiltro.length) {
            filtrados = filtrados.filter(a => (Array.isArray(a.tipos) ? a.tipos.some(t => filtro.tipoFiltro.includes(t)) : filtro.tipoFiltro.includes(a.tipo)));
        }
        if (filtro.localidadeFiltro) {
            filtrados = filtrados.filter(a => (a.localidade || a.local || '').toLowerCase().includes(filtro.localidadeFiltro));
        }
        filtrados = filtrados.filter(a => {
            const valor = parseFloat(a.valor || a.preco || 0);
            return valor >= filtro.precoMin && valor <= filtro.precoMax;
        });
        container.innerHTML += `<h4 class="mt-4">${titulo}</h4>`;
        if (!filtrados.length) {
            container.innerHTML += `<div class="alert alert-info">Nenhum anúncio encontrado.</div>`;
            continue;
        }
        container.innerHTML += `<div class="row">${filtrados.map(anuncio => `
            <div class="col-md-4 mb-3">
                <div class="card h-100 shadow-sm border-0 rounded-4">
                    <img src="${(anuncio.imagem_principal || (anuncio.imagens && anuncio.imagens[0]) || '/static/images/image.png')}" class="card-img-top" style="max-height:180px;object-fit:cover;border-radius:1rem 1rem 0 0;">
                    <div class="card-body d-flex flex-column">
                        <h5 class="card-title fw-bold text-primary">${anuncio.titulo || anuncio.quarto || '-'}</h5>
                        <p class="card-text text-muted">${anuncio.descricao || '-'}</p>
                        <p class="mb-1"><strong>Valor:</strong> <span class="text-success">R$ ${parseFloat(anuncio.valor || anuncio.preco || 0).toFixed(2)}</span></p>
                        <p class="mb-1"><strong>Localidade:</strong> ${anuncio.local || anuncio.localidade || '-'}</p>
                        <p class="mb-1"><strong>Nota:</strong> ${anuncio.nota || '-'}</p>
                        <p class="mb-1"><strong>Benefícios:</strong> ${(Array.isArray(anuncio.beneficios) ? anuncio.beneficios.map(b => `<span class='badge bg-light text-dark border me-1'>${b}</span>`).join('') : anuncio.beneficios || '-')}</p>
                        <a href="${anuncio.link_contato || '#'}" target="_blank" class="btn btn-success btn-sm mt-auto w-100">Reservar</a>
                    </div>
                </div>
            </div>
        `).join('')}</div>`;
    }
}

// Eventos para filtros
window.addEventListener('DOMContentLoaded', () => {
    document.getElementById('filtroTipoDashboard')?.addEventListener('change', aplicarFiltrosDashboard);
    document.getElementById('localidadeFiltro')?.addEventListener('input', aplicarFiltrosDashboard);
    document.getElementById('precoMin')?.addEventListener('input', aplicarFiltrosDashboard);
    document.getElementById('precoMax')?.addEventListener('input', aplicarFiltrosDashboard);
});
