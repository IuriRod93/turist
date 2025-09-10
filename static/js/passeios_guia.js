// Carregar passeios do guia no modal
function carregarPasseiosGuiaModal() {
  fetch('/api/v1/passeios/guia')
    .then(resp => resp.json())
    .then(passeios => {
      const lista = document.getElementById('listaPasseiosGuiaModal');
      if (!passeios.length) {
        lista.innerHTML = '<div class="alert alert-info">Nenhum passeio cadastrado.</div>';
        return;
      }
      let html = '<table class="table table-striped"><thead><tr><th>Título</th><th>Preço</th><th>Local</th><th>Status</th></tr></thead><tbody>';
      passeios.forEach(p => {
        html += `<tr><td>${p.titulo}</td><td>R$ ${p.preco_base.toFixed(2)}</td><td>${p.local_encontro}</td><td>${p.ativo ? 'Ativo' : 'Inativo'}</td></tr>`;
      });
      html += '</tbody></table>';
      lista.innerHTML = html;
    })
    .catch(() => {
      document.getElementById('listaPasseiosGuiaModal').innerHTML = '<div class="alert alert-danger">Erro ao carregar passeios.</div>';
    });
}

// Registrar novo passeio via modal
const formNovoPasseio = document.getElementById('formNovoPasseioGuia');
if (formNovoPasseio) {
  formNovoPasseio.addEventListener('submit', function(e) {
    e.preventDefault();
    const dados = {
      titulo: document.getElementById('tituloPasseio').value,
      descricao: document.getElementById('descricaoPasseio').value,
      preco_base: parseFloat(document.getElementById('precoPasseio').value),
  duracao_horas: 1, // Valor fixo para simplificar
  max_participantes: 10, // Valor fixo
  local_encontro: document.getElementById('localEncontroPasseio').value,
  data_evento: document.getElementById('dataPasseio').value,
  incluso: [],
  nao_incluso: [],
  requisitos: [],
  observacoes: '',
  imagem_principal: '',
  imagens: [],
  ativo: true
    };
    fetch('/api/v1/passeios/guia', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(dados)
    })
    .then(resp => resp.json())
    .then(resp => {
      document.getElementById('mensagemNovoPasseioGuia').innerHTML = '<div class="alert alert-success">Passeio registrado com sucesso!</div>';
      carregarPasseiosGuiaModal();
    })
    .catch(() => {
      document.getElementById('mensagemNovoPasseioGuia').innerHTML = '<div class="alert alert-danger">Erro ao registrar passeio.</div>';
    });
  });
}
