// JS para criar e listar anúncios de eventos/passeios da agência


function carregarAnunciosGuia() {
  const tbody = document.querySelector('#tabelaAnunciosGuia tbody');
  if (!tbody) return;
  tbody.innerHTML = '<tr><td colspan="11" class="text-center"><div class="spinner-border text-info"></div></td></tr>';
  fetch('/api/v1/anuncios/todos')
    .then(resp => resp.json())
    .then(anuncios => {
      tbody.innerHTML = '';
      // Unifica todos como "guia" (guia, passeio, viagem)
      const lista = [...(anuncios.guia || []), ...(anuncios.passeio || []), ...(anuncios.viagem || [])];
      if (!lista.length) {
        tbody.innerHTML = '<tr><td colspan="11" class="text-center text-info">Nenhum anúncio cadastrado.</td></tr>';
        return;
      }
      lista.forEach(a => {
        let imgHtml = '';
        if (Array.isArray(a.imagens) && a.imagens.length > 0) {
          imgHtml = `<img src='${a.imagens[0]}' alt='Imagem do Evento' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
        } else {
          imgHtml = `<img src='/static/images/image.png' alt='Imagem do Evento' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
        }
        tbody.innerHTML += `<tr>
          <td>${imgHtml}</td>
          <td>${a.titulo || '-'}</td>
          <td>${Array.isArray(a.tipos) ? a.tipos.join(', ') : (a.tipo_evento || '-')}</td>
          <td>${a.descricao || '-'}</td>
          <td>${a.local || a.localidade || '-'}</td>
          <td>${a.data_evento || a.data || '-'}</td>
          <td>${a.preco || a.valor ? (a.preco || a.valor).toFixed(2) : '-'}</td>
          <td>${a.link_contato ? `<a href='${a.link_contato}' target='_blank'>${a.link_contato}</a>` : '-'}</td>
          <td>${typeof a.nota !== 'undefined' ? a.nota : '-'}</td>
          <td>${Array.isArray(a.beneficios) ? a.beneficios.join(', ') : (a.beneficios || '-')}</td>
          <td><button class='btn btn-danger btn-sm' onclick='excluirAnuncio(${a.id})'>Excluir</button></td>
        </tr>`;
      });
    })
    .catch(() => {
      tbody.innerHTML = '<tr><td colspan="11" class="text-center text-danger">Erro ao carregar anúncios.</td></tr>';
    });
}



const formAnuncioGuia = document.getElementById('formAnuncioGuia');
if (formAnuncioGuia) {
  formAnuncioGuia.addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(formAnuncioGuia);
    // Imagens
    const files = document.getElementById('imagensAnuncio')?.files || [];
    formData.delete('imagens');
    for (let i = 0; i < files.length; i++) {
      formData.append('imagens', files[i]);
    }
    // Benefícios
    const beneficios = Array.from(document.querySelectorAll('#beneficiosAnuncioGuia input[type="checkbox"]:checked')).map(el => el.value);
    formData.delete('beneficios');
    beneficios.forEach(b => formData.append('beneficios', b));
    // Tipos: sempre envia como lista
    formData.delete('tipos');
    let tipoEvento = formData.get('tipo_evento') || 'guia';
    formData.append('tipos', tipoEvento);
    // Local
    let local = formData.get('local') || document.getElementById('localAnuncio')?.value || '';
    formData.set('local', local);
    // Preço
    let preco = formData.get('preco') || document.getElementById('precoAnuncio')?.value || '';
    if (preco && !isNaN(parseFloat(preco))) {
      formData.set('preco', parseFloat(preco));
    } else {
      formData.delete('preco');
    }
    // guia_id/user_id
    let userIdInput = document.getElementById('guiaId') || document.getElementById('userId');
    if (userIdInput && userIdInput.value && !isNaN(parseInt(userIdInput.value))) {
      formData.set('guia_id', parseInt(userIdInput.value));
      formData.set('user_id', parseInt(userIdInput.value));
    } else {
      formData.delete('guia_id');
      formData.delete('user_id');
    }
    // Remove campo nota para não enviar ao backend
    formData.delete('nota');
    // Validação dos obrigatórios
    let obrigatorios = ['titulo', 'descricao', 'local'];
    let faltando = obrigatorios.filter(campo => !formData.get(campo) || formData.get(campo).trim() === '');
    if (faltando.length) {
      document.getElementById('mensagemAnuncioGuia').innerHTML = `<div class="alert alert-danger">Preencha os campos obrigatórios: ${faltando.join(', ')}</div>`;
      return;
    }
    try {
      const resp = await fetch('/api/v1/anuncios/', {
        method: 'POST',
        body: formData
      });
      if (resp.ok) {
        document.getElementById('mensagemAnuncioGuia').innerHTML = '<div class="alert alert-success">Anúncio criado com sucesso!</div>';
        carregarAnunciosGuia();
        formAnuncioGuia.reset();
        window.parent.postMessage({ action: "atualizarDashboardCliente" }, "*");
      } else {
        let erro = 'Erro ao criar anúncio.';
        try {
          const errJson = await resp.json();
          if (typeof errJson.detail === 'string') {
            erro = errJson.detail;
          } else if (Array.isArray(errJson.detail)) {
            erro = errJson.detail.map(e => e.msg || JSON.stringify(e)).join('<br>');
          } else if (typeof errJson === 'object') {
            erro = JSON.stringify(errJson);
          }
        } catch {}
        document.getElementById('mensagemAnuncioGuia').innerHTML = `<div class="alert alert-danger">${erro}</div>`;
      }
    } catch (e) {
      document.getElementById('mensagemAnuncioGuia').innerHTML = '<div class="alert alert-danger">Erro ao criar anúncio.</div>';
    }
  });
}

document.addEventListener('DOMContentLoaded', carregarAnunciosGuia);

// Excluir anúncio (precisa estar no escopo global para funcionar no onclick do botão)
function excluirAnuncio(id) {
  if (!confirm('Tem certeza que deseja excluir este anúncio?')) return;
  fetch(`/api/v1/anuncios/${id}`, { method: 'DELETE' })
    .then(resp => {
      if (resp.ok) carregarAnunciosGuia();
      else alert('Erro ao excluir anúncio.');
    });
}
