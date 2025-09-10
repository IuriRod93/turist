// JS para criar e listar anúncios de frotista


async function carregarAnunciosFrotista() {
  const tbody = document.querySelector('#tabelaFrotista tbody');
  if (!tbody) return;
  tbody.innerHTML = '<tr><td colspan="15" class="text-center"><div class="spinner-border text-info"></div></td></tr>';
  try {
    const resp = await fetch('/api/v1/anuncios/todos');
    const anuncios = await resp.json();
    tbody.innerHTML = '';
    // Filtra só frotista
    const lista = anuncios.frotista || [];
    if (!lista.length) {
      tbody.innerHTML = '<tr><td colspan="15" class="text-center text-info">Nenhum anúncio de frota encontrado.</td></tr>';
      return;
    }
    lista.reverse().forEach(anuncio => {
      let imgHtml = '';
      if (Array.isArray(anuncio.imagens) && anuncio.imagens.length > 0) {
        imgHtml = `<img src='${anuncio.imagens[0]}' alt='Imagem da Frota' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
      } else if (anuncio.imagem_principal) {
        imgHtml = `<img src='${anuncio.imagem_principal}' alt='Imagem da Frota' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
      } else {
        imgHtml = `<img src='/static/images/image.png' alt='Imagem da Frota' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
      }
      tbody.innerHTML += `<tr>
        <td>${imgHtml}</td>
        <td>${anuncio.quarto || anuncio.nome_frota || '-'}</td>
        <td>R$ ${parseFloat(anuncio.valor).toFixed(2)}</td>
        <td>${anuncio.tipo_frota || anuncio.tipo_veiculo || '-'}</td>
        <td>${anuncio.marca || '-'}</td>
        <td>${anuncio.modelo || '-'}</td>
        <td>${anuncio.ano || '-'}</td>
        <td>${anuncio.capacidade || '-'}</td>
        <td>${anuncio.cor || '-'}</td>
        <td>${anuncio.placa || '-'}</td>
        <td>${anuncio.opcionais || '-'}</td>
        <td>${anuncio.localidade || '-'}</td>
        <td>${anuncio.nota || '-'}</td>
        <td>${Array.isArray(anuncio.beneficios) ? anuncio.beneficios.join(', ') : (anuncio.beneficios || '-')}</td>
        <td>${anuncio.detalhes || '-'}</td>
        <td><button class='btn btn-danger btn-sm' onclick='excluirAnuncioFrotista(${anuncio.id})'>Excluir</button></td>
      </tr>`;
    });
  } catch {
    tbody.innerHTML = '<tr><td colspan="15" class="text-center text-danger">Erro ao carregar anúncios.</td></tr>';
  }
}


const formAnuncioFrotista = document.getElementById('formAnuncioFrotista');
if (formAnuncioFrotista) {
  formAnuncioFrotista.addEventListener('submit', async function(e) {
    e.preventDefault();
  const form = e.target;
  const formData = new FormData(form);
  // Adiciona campo nota
  const nota = document.getElementById('nota').value;
  formData.set('nota', nota);
  // Garante que o campo tipos sempre tenha 'frotista'
  formData.set('tipos', JSON.stringify(['frotista']));
    // Benefícios como múltiplos campos (um por benefício)
    const beneficiosStr = document.getElementById('beneficios').value;
    const beneficiosArr = beneficiosStr.split(',').map(b => b.trim()).filter(Boolean);
    formData.delete('beneficios');
    beneficiosArr.forEach(b => formData.append('beneficios', b));
    // Imagem principal
    if (document.getElementById('imagem_principal').files[0]) {
      formData.set('imagem_principal', document.getElementById('imagem_principal').files[0]);
    }
    try {
      const resp = await fetch('/api/v1/anuncios/', {
        method: 'POST',
        body: formData
      });
      if (resp.ok) {
        form.reset();
        document.getElementById('mensagemAnuncioFrotista').innerHTML = '<div class="alert alert-success">Anúncio criado!';
        carregarAnunciosFrotista();
        if (typeof carregarFrotistaCards === 'function') {
          carregarFrotistaCards();
        }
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
        document.getElementById('mensagemAnuncioFrotista').innerHTML = `<div class="alert alert-danger">Erro: ${erro}</div>`;
      }
    } catch (e) {
      document.getElementById('mensagemAnuncioFrotista').innerHTML = '<div class="alert alert-danger">Erro ao criar anúncio.</div>';
    }
  });
}


window.addEventListener('DOMContentLoaded', carregarAnunciosFrotista);


async function excluirAnuncioFrotista(id) {
  if (!confirm('Tem certeza que deseja excluir este anúncio?')) return;
  try {
    const resp = await fetch(`/api/v1/anuncios/${id}`, { method: 'DELETE' });
    if (resp.ok) carregarAnunciosFrotista();
    else alert('Erro ao excluir anúncio.');
  } catch {
    alert('Erro ao excluir anúncio.');
  }
}
