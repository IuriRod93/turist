// Exibe anúncios de eventos/viagens públicos na home do cliente

function cardEventoPadrao(a, idx) {
  // Apenas imagem principal no card (sem swiper)
  let imgSrc = (Array.isArray(a.imagens) && a.imagens.length > 0) ? a.imagens[0] : '/static/images/image.png';
  let carouselHtml = `<img src='${imgSrc}' class='card-img-top' alt='Imagem do Evento' style='max-height:220px;object-fit:cover;'>`;
  const nota = (a.nota !== null && a.nota !== undefined) ? `<span class='badge bg-success'><i class='fas fa-star'></i> ${parseFloat(a.nota).toFixed(1)}</span>` : '';
  const beneficios = Array.isArray(a.beneficios) ? a.beneficios.map(b=>`<span class='badge rounded-pill text-bg-light border me-1'>${b}</span>`).join('') : '';
  // Preço destacado igual hospedagem
  const preco = a.preco ? `<strong class='text-primary fs-5'>R$ ${parseFloat(a.preco).toFixed(2)}</strong>` : '';
  // Localidade
  const cidade = a.local ? `<small class='text-muted'><i class='fas fa-map-marker-alt'></i> ${a.local}</small>` : '';
  // Data do evento com ícone de calendário
  let dataEvento = '';
  if (a.data_evento) {
    let data = new Date(a.data_evento);
    let dataFormatada = data.toLocaleDateString('pt-BR');
    dataEvento = `<small class='text-muted ms-2'><i class='fas fa-calendar-alt'></i> ${dataFormatada}</small>`;
  }
  
  // Adiciona informações do autor
  const autorHtml = a.publicado_por ? `
    <div class="d-flex align-items-center mt-2 mb-2">
      <img src="${a.publicado_por.foto || '/static/images/default_profile.png'}" 
           class="rounded-circle me-2" 
           width="32" 
           height="32" 
           alt="Foto do usuário">
      <span class="text-muted">Publicado por: ${a.publicado_por.nome}</span>
    </div>
  ` : '';
  
  return `<div class='col-md-4 mb-4'>
    <div class='card h-100 shadow-sm'>
      ${carouselHtml}
      <div class='card-body d-flex flex-column'>
        <div class='d-flex justify-content-between align-items-start'>
          <h5 class='card-title mb-1'>${a.titulo}</h5>
          ${nota}
        </div>
        <div>${cidade} ${dataEvento}</div>
        ${autorHtml}
        <p class='card-text mt-2'>${a.descricao || ''}</p>
        <div class='mb-2'>${beneficios}</div>
        <div class='mt-auto d-flex justify-content-between align-items-center'>
          ${preco}
          <button class='btn btn-warning btnVerOfertaEvento' data-idx='${idx}'>Ver oferta</button>
        </div>
      </div>
    </div>
  </div>`;
}

function carregarAnunciosEventosPublicos(filtros = {}) {
  // Busca todos os anúncios (eventos, passeios, viagens, guias, hospedagens, frotistas)
  fetch('/api/v1/anuncios')
    .then(resp => resp.json())
    .then(anuncios => {
      // Filtros locais (client-side)
      if (filtros.titulo) {
        anuncios = anuncios.filter(a => (a.titulo + ' ' + a.local).toLowerCase().includes(filtros.titulo.toLowerCase()));
      }
      if (filtros.data) {
        anuncios = anuncios.filter(a => a.data_evento === filtros.data);
      }
      if (filtros.precoMin) {
        anuncios = anuncios.filter(a => a.preco && a.preco >= filtros.precoMin);
      }
      if (filtros.precoMax) {
        anuncios = anuncios.filter(a => a.preco && a.preco <= filtros.precoMax);
      }
      if (filtros.tipo && filtros.tipo !== "") {
        const tipoFiltro = filtros.tipo.toLowerCase();
        anuncios = anuncios.filter(a => {
          // Aceita tipo_evento, tipos array ou ambos
          if (a.tipo_evento && a.tipo_evento.toLowerCase() === tipoFiltro) return true;
          if (Array.isArray(a.tipos) && a.tipos.map(t=>t.toLowerCase()).includes(tipoFiltro)) return true;
          return false;
        });
      }
      const container = document.getElementById('tabelaEventosPublicosContainer');
      if (!anuncios.length) {
        container.innerHTML = '<div class="alert alert-info">Nenhum evento ou viagem disponível no momento.</div>';
        return;
      }
      let html = `<div class="card mb-4">
        <div class="card-header bg-primary text-white"><i class="fas fa-calendar-alt"></i> Eventos e Viagens Disponíveis</div>
        <div class="card-body">
          <div class="table-responsive">
            <table class="table table-bordered align-middle" id="tabelaEventosPublicos">
              <thead class="table-light">
                <tr>
                  <th>Imagem</th>
                  <th>Título</th>
                  <th>Tipo</th>
                  <th>Descrição</th>
                  <th>Local</th>
                  <th>Data</th>
                  <th>Preço (R$)</th>
                  <th>Nota</th>
                  <th>Benefícios</th>
                  <th>Contato</th>
                  <th>Ações</th>
                </tr>
              </thead>
              <tbody>`;
      // Ordena os anúncios por data_evento (desc), depois por id (desc), mantendo a ordem original do backend para outros casos
      anuncios.sort((a, b) => {
        // Se ambos têm data_evento, ordena por data_evento desc
        if (a.data_evento && b.data_evento) {
          return new Date(b.data_evento) - new Date(a.data_evento);
        }
        // Se só um tem data_evento, ele vem primeiro
        if (a.data_evento) return -1;
        if (b.data_evento) return 1;
        // Se ambos têm id, ordena por id desc
        if (a.id && b.id) return b.id - a.id;
        return 0;
      });
      anuncios.forEach((a, idx) => {
        let imgHtml = '';
        if (Array.isArray(a.imagens) && a.imagens.length > 0) {
          imgHtml = `<img src='${a.imagens[0]}' alt='Imagem do Evento' class='rounded shadow-sm' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
        } else {
          imgHtml = `<img src='/static/images/image.png' alt='Imagem do Evento' class='rounded shadow-sm' style='max-width:90px;max-height:70px;object-fit:cover;'>`;
        }
        const nota = (a.nota !== null && a.nota !== undefined) ? `<span class='badge bg-success'><i class='fas fa-star'></i> ${parseFloat(a.nota).toFixed(1)}</span>` : '';
        const beneficios = Array.isArray(a.beneficios) ? a.beneficios.map(b=>`<span class='badge rounded-pill text-bg-light border me-1'>${b}</span>`).join('') : '';
        html += `<tr>
          <td>${imgHtml}</td>
          <td>${a.titulo}</td>
          <td>${a.tipo_evento || '-'}</td>
          <td>${a.descricao || ''}</td>
          <td>${a.local || ''}</td>
          <td>${a.data_evento ? new Date(a.data_evento).toLocaleDateString('pt-BR') : '-'}</td>
          <td>${a.preco ? 'R$ ' + parseFloat(a.preco).toFixed(2) : '-'}</td>
          <td>${nota}</td>
          <td>${beneficios}</td>
          <td>${a.link_contato ? `<a href='${a.link_contato}' target='_blank'>${a.link_contato}</a>` : '-'}</td>
          <td><button class='btn btn-warning btn-sm btnVerOfertaEvento' data-anuncio-id='${a.id}'>Ver oferta</button></td>
        </tr>`;
      });
      html += `</tbody></table></div></div></div>`;
      container.innerHTML = html;
    })
    .catch(() => {
      document.getElementById('cardsEventosPublicos').innerHTML = '<div class="alert alert-danger">Erro ao carregar eventos.</div>';
    });
}

document.addEventListener('DOMContentLoaded', function() {
  carregarAnunciosEventosPublicos();
  const form = document.getElementById('formFiltroEventos');
  if (form) {
    form.addEventListener('submit', function(e) {
      e.preventDefault();
      const filtros = {
        titulo: document.getElementById('filtroTituloEvento').value,
        data: document.getElementById('filtroDataEvento').value,
        precoMin: parseFloat(document.getElementById('filtroPrecoMinEvento').value) || undefined,
        precoMax: parseFloat(document.getElementById('filtroPrecoMaxEvento').value) || undefined,
        tipo: document.getElementById('filtroTipoEvento').value
      };
      carregarAnunciosEventosPublicos(filtros);
    });
  }

  // Modal de detalhes do evento/guia (sem botão Reservar para guias)
  if (!document.getElementById('modalEventoOferta')) {
    document.body.insertAdjacentHTML('beforeend', `
    <div class="modal fade" id="modalEventoOferta" tabindex="-1" aria-hidden="true">
      <div class="modal-dialog modal-lg modal-dialog-centered">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Oferta</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Fechar"></button>
          </div>
          <div class="modal-body">
            <div class="row g-3">
              <div class="col-md-6">
                <div id="carouselModalEvento" class="carousel slide" data-bs-ride="carousel">
                  <div class="carousel-inner" id="carouselModalEventoInner"></div>
                  <button class="carousel-control-prev" type="button" data-bs-target="#carouselModalEvento" data-bs-slide="prev">
                    <span class="carousel-control-prev-icon"></span>
                  </button>
                  <button class="carousel-control-next" type="button" data-bs-target="#carouselModalEvento" data-bs-slide="next">
                    <span class="carousel-control-next-icon"></span>
                  </button>
                </div>
              </div>
              <div class="col-md-6">
                <h5 id="eventoModalTitulo"></h5>
                <div class="mb-1"><span id="eventoModalNota" class="badge bg-success"></span> <span class="badge bg-info text-dark me-1" id="eventoModalTipo"></span> <small id="eventoModalLocal"></small></div>
                <p id="eventoModalDesc" class="mb-2"></p>
                <div id="eventoModalBeneficios" class="mb-2"></div>
                <div class="d-flex justify-content-between align-items-center mb-2">
                  <strong class="text-primary fs-5" id="eventoModalPreco"></strong>
                  <a id="eventoModalContato" class="btn btn-outline-success" target="_blank"><i class="fab fa-whatsapp"></i> Contato</a>
                </div>
                <hr>
                <div id="reservaGuiaContainer" style="display:none">
                  <div class="mb-2"><strong>Solicitar reserva</strong></div>
                  <div class="row g-2">
                    <div class="col-12"><input class="form-control" id="resNomeEvento" placeholder="Seu nome"></div>
                    <div class="col-12"><input class="form-control" id="resEmailEvento" placeholder="Seu e-mail" type="email"></div>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <div class="modal-footer">
            <button class="btn btn-secondary" data-bs-dismiss="modal">Fechar</button>
            <button class="btn btn-primary" id="btnReservarEvento" style="display:none">Reservar</button>
          </div>
        </div>
      </div>
    </div>`);
  }

  // Delegação para abrir modal ao clicar em "Ver oferta"
  document.body.addEventListener('click', function(e) {
    if (e.target.classList.contains('btnVerOfertaEvento')) {
      const anuncioId = e.target.getAttribute('data-anuncio-id');
      // Busca todos os anúncios e encontra o correto
      fetch('/api/v1/anuncios')
        .then(resp => resp.json())
        .then(anuncios => {
          const a = anuncios.find(an => String(an.id) === String(anuncioId));
          if (!a) return;
          // Preenche campos do modal
          document.getElementById('eventoModalTitulo').textContent = a.titulo;
          document.getElementById('eventoModalTipo').textContent = a.tipo_evento || (a.tipos && a.tipos[0]) || '';
          document.getElementById('eventoModalLocal').textContent = a.local || a.localidade || '';
          document.getElementById('eventoModalDesc').textContent = a.descricao;
          document.getElementById('eventoModalNota').textContent = (a.nota!=null)? `${parseFloat(a.nota).toFixed(1)}` : '';
          // Benefícios
          const benef = Array.isArray(a.beneficios) ? a.beneficios.map(b=>`<span class='badge rounded-pill text-bg-light border me-1'>${b}</span>`).join('') : '';
          document.getElementById('eventoModalBeneficios').innerHTML = benef;
          // Preço
          document.getElementById('eventoModalPreco').textContent = a.preco ? `R$ ${a.preco.toFixed(2)}` : (a.valor ? `R$ ${a.valor.toFixed(2)}` : '-');
          // WhatsApp/Contato
          const contatoEl = document.getElementById('eventoModalContato');
          if (a.link_contato && a.link_contato.startsWith('https://wa.me/')) {
            contatoEl.href = a.link_contato;
            contatoEl.innerHTML = '<i class="fab fa-whatsapp"></i> WhatsApp';
          } else if (a.link_contato) {
            contatoEl.href = a.link_contato;
            contatoEl.textContent = 'Contato';
          } else {
            contatoEl.href = '#';
            contatoEl.textContent = '-';
          }
          // Carrossel de imagens
          const inner = document.getElementById('carouselModalEventoInner');
          if (Array.isArray(a.imagens) && a.imagens.length > 0) {
            inner.innerHTML = a.imagens.map((img, i) => `<div class='carousel-item${i === 0 ? ' active' : ''}'><img src='${img}' class='d-block w-100 rounded' style='max-height:320px;object-fit:cover;'></div>`).join('');
          } else {
            inner.innerHTML = `<div class='carousel-item active'><img src='/static/images/image.png' class='d-block w-100 rounded' style='max-height:320px;object-fit:cover;'></div>`;
          }
          // Limpa campos do formulário
          document.getElementById('resNomeEvento').value = '';
          document.getElementById('resEmailEvento').value = '';
          // Se for guia, esconde o formulário de reserva e botão reservar
          if ((a.tipo_evento && a.tipo_evento.toLowerCase() === 'guia') || (a.tipos && a.tipos.includes('guia'))) {
            document.getElementById('reservaGuiaContainer').style.display = 'none';
            document.getElementById('btnReservarEvento').style.display = 'none';
          } else {
            document.getElementById('reservaGuiaContainer').style.display = '';
            document.getElementById('btnReservarEvento').style.display = '';
          }
          // Abre o modal
          const modal = new bootstrap.Modal(document.getElementById('modalEventoOferta'));
          modal.show();
          // Botão Reservar (apenas se não for guia)
          document.getElementById('btnReservarEvento').onclick = async function() {
            if ((a.tipo_evento && a.tipo_evento.toLowerCase() === 'guia') || (a.tipos && a.tipos.includes('guia'))) return;
            const nome = document.getElementById('resNomeEvento').value.trim();
            const email = document.getElementById('resEmailEvento').value.trim();
            if (!nome || !email) {
              alert('Preencha todos os campos para solicitar a reserva.');
              return;
            }
            // Envia solicitação de reserva
            fetch('/api/v1/reservas', {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({
                nome_cliente: nome,
                email_cliente: email,
                anuncio_id: a.id,
                quantidade_pessoas: 1
              })
            })
            .then(async resp => {
              let data = null;
              try { data = await resp.json(); } catch {}
              if (resp.ok && data && data.id) {
                // Notificação (opcional, depende do backend)
                fetch('/api/v1/notificacoes/', {
                  method: 'POST',
                  headers: { 'Content-Type': 'application/json' },
                  body: JSON.stringify({
                    titulo: 'Nova reserva',
                    mensagem: `Reserva feita para o anúncio ${a.titulo || a.id}`
                  })
                });
                // Abre WhatsApp se houver link
                if (a.link_contato && a.link_contato.startsWith('https://wa.me/')) {
                  window.open(a.link_contato, '_blank');
                }
                modal.hide();
              } else {
                alert('Erro ao solicitar reserva.');
              }
            })
            .catch(() => alert('Erro ao solicitar reserva.'));
          };
        });
    }
  });
});
