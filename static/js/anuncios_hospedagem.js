// JS para listar e excluir anúncios de hospedagem igual frotista

async function carregarAnunciosHospedagem() {
  const tbody = document.querySelector('#tabelaAnuncios tbody');
  if (!tbody) return;
  tbody.innerHTML = '<tr><td colspan="11" class="text-center"><div class="spinner-border text-info"></div></td></tr>';
  try {
    const resp = await fetch('/api/v1/anuncios/todos');
    const anuncios = await resp.json();
    tbody.innerHTML = '';
    const lista = anuncios.hospedagem || [];
    if (!lista.length) {
      tbody.innerHTML = '<tr><td colspan="11" class="text-center text-info">Nenhum anúncio de hospedagem encontrado.</td></tr>';
      return;
    }
    lista.reverse().forEach(anuncio => {
      let imgHtml = '';
      if (Array.isArray(anuncio.imagens) && anuncio.imagens.length > 0) {
        imgHtml = `<img src='${anuncio.imagens[0]}' alt='Imagem' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
      } else if (anuncio.imagem_principal) {
        imgHtml = `<img src='${anuncio.imagem_principal}' alt='Imagem' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
      } else {
        imgHtml = `<img src='/static/images/image.png' alt='Imagem' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
      }
      tbody.innerHTML += `<tr>
        <td>${imgHtml}</td>
        <td>${anuncio.quarto || '-'}</td>
        <td>R$ ${parseFloat(anuncio.valor).toFixed(2)}</td>
        <td>${Array.isArray(anuncio.tipos) ? anuncio.tipos.join(', ') : (anuncio.tipos || '-')}</td>
        <td>${anuncio.localidade || '-'}</td>
        <td>${anuncio.nota || '-'}</td>
        <td>${Array.isArray(anuncio.beneficios) ? anuncio.beneficios.join(', ') : (anuncio.beneficios || '-')}</td>
        <td>${anuncio.descricao || '-'}</td>
        <td>
          <div class="d-flex align-items-center">
            <img src="${anuncio.publicado_por?.foto || '/static/images/default_profile.png'}" 
                 class="rounded-circle me-2" 
                 width="32" 
                 height="32" 
                 alt="Foto do usuário">
            <span>${anuncio.publicado_por?.nome || 'Usuário não encontrado'}</span>
          </div>
        </td>
        <td><button class='btn btn-danger btn-sm' onclick='excluirAnuncioHospedagem(${anuncio.id})'>Excluir</button></td>
      </tr>`;
    });
  } catch {
    tbody.innerHTML = '<tr><td colspan="11" class="text-center text-danger">Erro ao carregar anúncios.</td></tr>';
  }
}

window.addEventListener('DOMContentLoaded', carregarAnunciosHospedagem);

async function excluirAnuncioHospedagem(id) {
  if (!confirm('Tem certeza que deseja excluir este anúncio?')) return;
  try {
    const resp = await fetch(`/api/v1/anuncios/${id}`, { method: 'DELETE' });
    if (resp.ok) carregarAnunciosHospedagem();
    else alert('Erro ao excluir anúncio.');
  } catch {
    alert('Erro ao excluir anúncio.');
  }
}
