// JS para listar e excluir anúncios de guia igual frotista

async function carregarAnunciosGuiaLista() {
  const tbody = document.querySelector('#tabelaAnunciosGuia tbody');
  if (!tbody) return;
  tbody.innerHTML = '<tr><td colspan="11" class="text-center"><div class="spinner-border text-info"></div></td></tr>';
  try {
    const resp = await fetch('/api/v1/anuncios/todos');
    const anuncios = await resp.json();
    tbody.innerHTML = '';
    // Unifica guia, passeio e viagem
    const lista = [...(anuncios.guia || []), ...(anuncios.passeio || []), ...(anuncios.viagem || [])];
    if (!lista.length) {
      tbody.innerHTML = '<tr><td colspan="11" class="text-center text-info">Nenhum anúncio de guia encontrado.</td></tr>';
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
        <td>${anuncio.titulo || '-'}</td>
        <td>${Array.isArray(anuncio.tipos) ? anuncio.tipos.join(', ') : (anuncio.tipo_evento || '-')}</td>
        <td>${anuncio.descricao || '-'}</td>
        <td>${anuncio.local || anuncio.localidade || '-'}</td>
        <td>${anuncio.data_evento || anuncio.data || '-'}</td>
        <td>${anuncio.preco || anuncio.valor ? (anuncio.preco || anuncio.valor).toFixed(2) : '-'}</td>
        <td>${anuncio.link_contato ? `<a href='${anuncio.link_contato}' target='_blank'>${anuncio.link_contato}</a>` : '-'}</td>
        <td>${typeof anuncio.nota !== 'undefined' ? anuncio.nota : '-'}</td>
        <td>${Array.isArray(anuncio.beneficios) ? anuncio.beneficios.join(', ') : (anuncio.beneficios || '-')}</td>
        <td><button class='btn btn-danger btn-sm' onclick='excluirAnuncioGuia(${anuncio.id})'>Excluir</button></td>
      </tr>`;
    });
  } catch {
    tbody.innerHTML = '<tr><td colspan="11" class="text-center text-danger">Erro ao carregar anúncios.</td></tr>';
  }
}

window.addEventListener('DOMContentLoaded', carregarAnunciosGuiaLista);

async function excluirAnuncioGuia(id) {
  if (!confirm('Tem certeza que deseja excluir este anúncio?')) return;
  try {
    const resp = await fetch(`/api/v1/anuncios/${id}`, { method: 'DELETE' });
    if (resp.ok) carregarAnunciosGuiaLista();
    else alert('Erro ao excluir anúncio.');
  } catch {
    alert('Erro ao excluir anúncio.');
  }
}
