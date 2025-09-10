// JS para página de frotistas do cliente

function cardFrotista(a) {
    const img = a.imagem_principal ? a.imagem_principal : '/static/images/image.png';
    const titulo = a.modelo || a.titulo || a.nome || 'Frota';
    const cidade = a.localidade ? `<small class="text-muted"><i class='fas fa-map-marker-alt'></i> ${a.localidade}</small>` : '';
    return `
    <div class='col-md-4 mb-4'>
        <div class='card h-100 shadow-sm border-info'>
            <img src='${img}' class='card-img-top' alt='${titulo}' style='object-fit:cover; height:220px;'>
            <div class='card-body d-flex flex-column'>
                <h5 class='card-title mb-1 text-info fw-bold'>${titulo}</h5>
                ${cidade}
                <p class='card-text mt-2'>${a.descricao || ''}</p>
                <div class='mt-auto d-flex justify-content-between align-items-center'>
                    <strong class='text-info fs-5'>R$ ${parseFloat(a.valor).toFixed(2)}</strong>
                    <button class='btn btn-warning btnVerOferta' data-id='${a.id}'>Ver oferta</button>
                </div>
            </div>
        </div>
    </div>`;
}

async function carregarFrotistas() {
    const lista = document.getElementById('listaFrotistas');
    if (!lista) return;
    lista.innerHTML = '<div class="text-center text-muted">Carregando...</div>';
    try {
        const resp = await fetch('/api/v1/anuncios/frotistas');
        const arr = await resp.json();
        if (!Array.isArray(arr) || arr.length === 0) {
            lista.innerHTML = '<div class="alert alert-info">Nenhuma frota encontrada.</div>';
            return;
        }
        lista.innerHTML = arr.map(cardFrotista).join('');
    } catch {
        lista.innerHTML = '<div class="alert alert-danger">Erro ao carregar frotistas.</div>';
    }
}

document.addEventListener('DOMContentLoaded', carregarFrotistas);
