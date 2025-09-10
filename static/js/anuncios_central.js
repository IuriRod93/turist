// Renderiza tabela de frotista
function renderTabelaFrotista(anuncios) {
    const tabela = document.getElementById('tabelaAnunciosFrotista');
    if (!tabela) return;
    const tbody = tabela.querySelector('tbody');
    tbody.innerHTML = '';
    anuncios.forEach(anuncio => {
        tbody.innerHTML += `
            <tr>
                <td><img src="${anuncio.imagem_principal || (anuncio.imagens && anuncio.imagens[0]) || '/static/images/image.png'}" style="max-width:60px;max-height:60px;"></td>
                <td>${anuncio.quarto || anuncio.titulo || '-'}</td>
                <td>R$ ${parseFloat(anuncio.valor || anuncio.preco || 0).toFixed(2)}</td>
                <td>${Array.isArray(anuncio.tipos) ? anuncio.tipos.join(', ') : anuncio.tipos || '-'}</td>
                <td>${anuncio.localidade || anuncio.local || '-'}</td>
                <td>${anuncio.nota !== undefined && anuncio.nota !== null ? anuncio.nota : '-'}</td>
                <td>${Array.isArray(anuncio.beneficios) ? anuncio.beneficios.join(', ') : anuncio.beneficios || '-'}</td>
                <td>${anuncio.descricao || '-'}</td>
                <td>${anuncio.detalhes || '-'}</td>
                <td><button class="btn btn-danger btn-sm" onclick="removerAnuncio(${anuncio.id})">Remover</button></td>
            </tr>
        `;
    });
}

// Renderiza tabela de guia
function renderTabelaGuia(anuncios) {
    const tabela = document.getElementById('tabelaAnunciosGuia');
    if (!tabela) return;
    const tbody = tabela.querySelector('tbody');
    tbody.innerHTML = '';
    anuncios.forEach(anuncio => {
        tbody.innerHTML += `
            <tr>
                <td><img src="${anuncio.imagem_principal || (anuncio.imagens && anuncio.imagens[0]) || '/static/images/image.png'}" style="max-width:60px;max-height:60px;"></td>
                <td>${anuncio.titulo || '-'}</td>
                <td>${Array.isArray(anuncio.tipos) ? anuncio.tipos.join(', ') : anuncio.tipos || '-'}</td>
                <td>${anuncio.local || anuncio.localidade || '-'}</td>
                <td>${anuncio.nota !== undefined && anuncio.nota !== null ? anuncio.nota : '-'}</td>
                <td>${Array.isArray(anuncio.beneficios) ? anuncio.beneficios.join(', ') : anuncio.beneficios || '-'}</td>
                <td>${anuncio.descricao || '-'}</td>
                <td>${anuncio.detalhes || '-'}</td>
                <td><button class="btn btn-danger btn-sm" onclick="removerAnuncio(${anuncio.id})">Remover</button></td>
            </tr>
        `;
    });
}
// Renderiza tabela de hospedagem
function renderTabelaHospedagem(anuncios) {
    const tabela = document.getElementById('tabelaAnunciosHospedagem');
    if (!tabela) return;
    const tbody = tabela.querySelector('tbody');
    tbody.innerHTML = '';
    anuncios.forEach(anuncio => {
        tbody.innerHTML += `
            <tr>
                <td><img src="${anuncio.imagem_principal || (anuncio.imagens && anuncio.imagens[0]) || '/static/images/image.png'}" style="max-width:60px;max-height:60px;"></td>
                <td>${anuncio.quarto || anuncio.titulo || '-'}</td>
                <td>R$ ${parseFloat(anuncio.valor || anuncio.preco || 0).toFixed(2)}</td>
                <td>${Array.isArray(anuncio.tipos) ? anuncio.tipos.join(', ') : anuncio.tipos || '-'}</td>
                <td>${anuncio.localidade || anuncio.local || '-'}</td>
                <td>${anuncio.nota !== undefined && anuncio.nota !== null ? anuncio.nota : '-'}</td>
                <td>${Array.isArray(anuncio.beneficios) ? anuncio.beneficios.join(', ') : anuncio.beneficios || '-'}</td>
                <td>${anuncio.descricao || '-'}</td>
                <td>${anuncio.detalhes || '-'}</td>
                <td><button class="btn btn-danger btn-sm" onclick="removerAnuncio(${anuncio.id})">Remover</button></td>
            </tr>
        `;
    });
}

// Função para remover anúncio
async function removerAnuncio(id) {
    if (!confirm('Deseja realmente remover este anúncio?')) return;
    const resp = await fetch(`/api/v1/anuncios/${id}`, { method: 'DELETE' });
    if (resp.ok) {
        window.location.reload();
    } else {
        alert('Erro ao remover anúncio.');
    }
}
// JS centralizado para busca e exibição dos anúncios em todas as páginas do cliente
// Este arquivo pode ser incluído em dashboard, hospedagens, frotistas, guias, etc.

async function fetchTodosAnuncios() {
    const resp = await fetch('/api/v1/anuncios/todos');
    const anunciosPorCategoria = await resp.json();
    return anunciosPorCategoria;
}

// Renderização estilo Trivago para dashboard do cliente
function renderDashboardCliente(anunciosPorCategoria) {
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
        container.innerHTML += `<h4 class="mt-4">${titulo}</h4>`;
        if (!anuncios.length) {
            container.innerHTML += `<div class="alert alert-info">Nenhum anúncio encontrado.</div>`;
            continue;
        }
        container.innerHTML += `<div class="row">${anuncios.map(anuncio => `
            <div class="col-md-4 mb-3">
                <div class="card h-100 shadow-sm">
                    <img src="${(anuncio.imagem_principal || (anuncio.imagens && anuncio.imagens[0]) || '/static/images/image.png')}" class="card-img-top" style="max-height:180px;object-fit:cover;">
                    <div class="card-body">
                        <h5 class="card-title">${anuncio.titulo || anuncio.quarto || '-'}</h5>
                        <p class="card-text">${anuncio.descricao || '-'}</p>
                        <p class="mb-1"><strong>Valor:</strong> R$ ${parseFloat(anuncio.valor || anuncio.preco || 0).toFixed(2)}</p>
                        <p class="mb-1"><strong>Localidade:</strong> ${anuncio.localidade || anuncio.local || '-'}</p>
                        <p class="mb-1"><strong>Nota:</strong> ${anuncio.nota !== undefined && anuncio.nota !== null ? anuncio.nota : '-'}</p>
                        <p class="mb-1"><strong>Benefícios:</strong> ${(Array.isArray(anuncio.beneficios) ? anuncio.beneficios.join(', ') : anuncio.beneficios || '-')}</p>
                        <p class="mb-1"><strong>Detalhes:</strong> ${anuncio.detalhes || '-'}</p>
                        <div class="mb-1"><strong>Imagens:</strong> ${anuncio.imagens && anuncio.imagens.length > 1 ? anuncio.imagens.slice(1).map(img => `<img src='${img}' style='max-width:40px;max-height:40px;margin-right:2px;'>`).join('') : '-'}</div>
                        <a href="${anuncio.link_contato || '#'}" target="_blank" class="btn btn-success btn-sm mt-2">Reservar</a>
                    </div>
                </div>
            </div>
        `).join('')}</div>`;
    }
}

// Exemplo de uso para dashboard do cliente
window.addEventListener('DOMContentLoaded', async () => {
    const anunciosPorCategoria = await fetchTodosAnuncios();
    // Cards principais na página
    renderDashboardCliente(anunciosPorCategoria);
    // Tabelas por tipo na parte inferior
    if (anunciosPorCategoria.hospedagem) {
        renderTabelaHospedagem(anunciosPorCategoria.hospedagem);
    }
    if (anunciosPorCategoria.frotista) {
        renderTabelaFrotista(anunciosPorCategoria.frotista);
    }
    if (anunciosPorCategoria.guia) {
        renderTabelaGuia(anunciosPorCategoria.guia);
    }
});

// Para páginas específicas, basta filtrar e renderizar só a categoria desejada
// Exemplo para hospedagens:
// window.addEventListener('DOMContentLoaded', async () => {
//     const anunciosPorCategoria = await fetchTodosAnuncios();
//     renderDashboardCliente({ hospedagem: anunciosPorCategoria.hospedagem });
// });
