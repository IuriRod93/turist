// Exibe apenas os anúncios do usuário logado na tabela de hospedagem


async function carregarMeusAnunciosHospedagem() {
    const tabela = document.getElementById('tabelaAnuncios');
    const userIdInput = document.getElementById('userId');
    if (!tabela || !userIdInput) return;
    const userId = userIdInput.value;
    const resp = await fetch('/api/v1/anuncios/todos');
    const data = await resp.json();
    const anuncios = data.hospedagem || [];
    const tbody = tabela.querySelector('tbody');
    tbody.innerHTML = '';
    if (!anuncios.length) {
        tbody.innerHTML = '<tr><td colspan="10" class="text-center text-info">Nenhum anúncio cadastrado.</td></tr>';
        return;
    }
    anuncios.forEach(a => {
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
}

document.addEventListener('DOMContentLoaded', carregarMeusAnunciosHospedagem);

// Atualiza a tabela após criar anúncio
window.addEventListener('message', function(event) {
    if (event.data && event.data.action === 'atualizarDashboardCliente') {
        carregarMeusAnunciosHospedagem();
    }
});
