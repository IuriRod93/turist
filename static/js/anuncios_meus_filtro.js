// JS para exibir anúncios do usuário logado em qualquer página e aplicar filtros por tipo
function exibirMeusAnuncios(tipo) {
    const tabela = document.getElementById('tabelaAnuncios');
    const userIdInput = document.getElementById('userId');
    if (!tabela || !userIdInput) return;
    const userId = userIdInput.value;
    fetch(`/api/v1/anuncios/?tipo=${tipo}`)
        .then(resp => resp.json())
        .then(anuncios => {
            const meus = anuncios.filter(a => String(a.user_id) === String(userId));
            const tbody = tabela.querySelector('tbody');
            tbody.innerHTML = '';
            if (!meus.length) {
                tbody.innerHTML = `<tr><td colspan="10" class="text-center text-info">Nenhum anúncio cadastrado.</td></tr>`;
                return;
            }
            meus.forEach(a => {
                let imgHtml = '';
                if (Array.isArray(a.imagens) && a.imagens.length > 0) {
                    imgHtml = `<img src='${a.imagens[0]}' alt='Imagem' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
                } else {
                    imgHtml = `<img src='${a.imagem_principal || '/static/images/image.png'}' alt='Imagem' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
                }
                tbody.innerHTML += `<tr>
                    <td>${imgHtml}</td>
                    <td>${a.quarto || '-'}</td>
                    <td>${a.valor ? a.valor.toFixed(2) : '-'}</td>
                    <td>${Array.isArray(a.tipos) ? a.tipos.join(', ') : (a.tipos || '-')}</td>
                    <td>${a.localidade || '-'}</td>
                    <td>${a.nota || '-'}</td>
                    <td>${Array.isArray(a.beneficios) ? a.beneficios.join(', ') : (a.beneficios || '-')}</td>
                    <td>${a.descricao || '-'}</td>
                    <td>${a.detalhes || '-'}</td>
                    <td><a href='${a.link_contato || '#'}' target='_blank' class='btn btn-success btn-sm'>Testar Link</a></td>
                </tr>`;
            });
        });
}

// Exemplo de uso: exibirMeusAnuncios('hospedagem');
// Para outras páginas, basta chamar exibirMeusAnuncios('frotista'), exibirMeusAnuncios('guia'), etc.

document.addEventListener('DOMContentLoaded', function() {
    // Detecta tipo da página pelo id do body ou outro critério
    let tipo = 'hospedagem';
    if (document.body.classList.contains('pagina-frotista')) tipo = 'frotista';
    if (document.body.classList.contains('pagina-guia')) tipo = 'guia';
    if (document.body.classList.contains('pagina-passeio')) tipo = 'passeio';
    if (document.body.classList.contains('pagina-viagem')) tipo = 'viagem';
    exibirMeusAnuncios(tipo);
});
