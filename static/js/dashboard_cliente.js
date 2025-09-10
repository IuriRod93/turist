// Dashboard Cliente - Carrega e renderiza hospedagens, frotistas e eventos/gias



function cardHospedagem(a) {
    const img = a.imagem_principal ? a.imagem_principal : '/static/images/image.png';
    const titulo = a.titulo || a.quarto || a.nome;
    const cidade = a.localidade ? `<small class="text-muted"><i class='fas fa-map-marker-alt'></i> ${a.localidade}</small>` : '';
    const nota = (a.nota !== null && a.nota !== undefined) ? `<span class='badge bg-success'><i class='fas fa-star'></i> ${parseFloat(a.nota).toFixed(1)}</span>` : '';
    const beneficios = Array.isArray(a.beneficios) ? a.beneficios.slice(0,4).map(b => `<span class='badge rounded-pill text-bg-light border me-1'>${b}</span>`).join('') : '';
    return `
    <div class='col-md-4 mb-4'>
        <div class='card h-100 shadow-sm'>
            <img src='${img}' class='card-img-top' alt='${titulo}' style='object-fit:cover; height:220px;'>
            <div class='card-body d-flex flex-column'>
                <div class='d-flex justify-content-between align-items-start'>
                    <h5 class='card-title mb-1 fw-bold'>${titulo}</h5>
                    ${nota}
                </div>
                ${cidade}
                <p class='card-text mt-2'>${a.descricao || ''}</p>
                <div class='mb-2'>${beneficios}</div>
                <div class='mt-auto d-flex justify-content-between align-items-center'>
                    <strong class='text-primary fs-5'>R$ ${parseFloat(a.valor).toFixed(2)}</strong>
                    <button class='btn btn-warning btnVerOferta' data-id='${a.id}'>Ver oferta</button>
                </div>
            </div>
        </div>
    </div>`;
}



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



function cardGuiaEvento(a) {
    const img = a.imagem_principal ? a.imagem_principal : '/static/images/image.png';
    const titulo = a.titulo || a.nome;
    const cidade = a.localidade ? `<small class="text-muted"><i class='fas fa-map-marker-alt'></i> ${a.localidade}</small>` : '';
    const dataEvento = a.data_evento ? `<small class='text-muted ms-2'><i class='fas fa-calendar-alt'></i> ${new Date(a.data_evento).toLocaleDateString('pt-BR')}</small>` : '';
    return `
    <div class='col-md-4 mb-4'>
        <div class='card h-100 shadow-sm border-success'>
            <img src='${img}' class='card-img-top' alt='${titulo}' style='object-fit:cover; height:220px;'>
            <div class='card-body d-flex flex-column'>
                <h5 class='card-title mb-1 text-success fw-bold'>${titulo}</h5>
                <div>${cidade} ${dataEvento}</div>
                <p class='card-text mt-2'>${a.descricao || ''}</p>
                <div class='mt-auto d-flex justify-content-between align-items-center'>
                    <strong class='text-success fs-5'>${a.valor !== undefined && a.valor !== null ? ('R$ ' + parseFloat(a.valor).toFixed(2)) : ''}</strong>
                    <button class='btn btn-warning btnVerOferta' data-id='${a.id}'>Ver oferta</button>
                </div>
            </div>
        </div>
    </div>`;
}
// Handler para abrir modal de oferta ao clicar em "Ver oferta"
document.addEventListener('click', async function(e) {
    if (e.target.classList.contains('btnVerOferta')) {
        console.log('[DEBUG] Clique em Ver Oferta detectado');
        const id = e.target.getAttribute('data-id');
        if (!id) { console.warn('[DEBUG] Botão sem data-id'); return; }
        const modalEl = document.getElementById('modalOferta');
        if (!modalEl) { console.error('[DEBUG] Modal #modalOferta não encontrado no DOM!'); return; }
        const resp = await fetch(`/api/v1/anuncios/${id}`);
        if (!resp.ok) { console.error('[DEBUG] Falha ao buscar anúncio'); return; }
        const a = await resp.json();
        document.getElementById('ofertaTitulo').textContent = a.titulo || a.quarto;
        document.getElementById('ofertaDesc').textContent = a.descricao || '';
        document.getElementById('ofertaLocal').textContent = a.localidade ? `• ${a.localidade}` : '';
        document.getElementById('ofertaPreco').textContent = `R$ ${parseFloat(a.valor).toFixed(2)}`;
        document.getElementById('ofertaNota').textContent = (a.nota!=null)? `${parseFloat(a.nota).toFixed(1)}` : '';
        const benef = Array.isArray(a.beneficios) ? a.beneficios.map(b=>`<span class='badge rounded-pill text-bg-light border me-1'>${b}</span>`).join('') : '';
        document.getElementById('ofertaBeneficios').innerHTML = benef;
        const wrap = document.getElementById('swiperWrapper');
        const imagens = [a.imagem_principal, ...(Array.isArray(a.imagens)?a.imagens:[])].filter(Boolean);
        wrap.innerHTML = imagens.length ? imagens.map(src => `<div class='swiper-slide'><img src='${src}' class='w-100 rounded' alt='img'></div>`).join('') : `<div class='swiper-slide'><img src='/static/images/image.png' class='w-100 rounded' alt='img'></div>`;
        if (window.swiperInst) window.swiperInst.destroy(true, true);
        window.swiperInst = new Swiper('#swiperOferta', { loop: true, pagination: { el: '.swiper-pagination' }, navigation: { nextEl: '.swiper-button-next', prevEl: '.swiper-button-prev' } });
        const link = a.link_contato || '#';
        const contatoEl = document.getElementById('ofertaContato');
        contatoEl.href = link;
        contatoEl.style.display = link && link !== '#' ? '' : 'none';
        // EXIBIR O MODAL APÓS PREENCHER OS DADOS
        var modal = new bootstrap.Modal(modalEl);
        modal.show();
        document.getElementById('btnReservarOferta').onclick = () => {
            // Função corrigida: reservar, salvar ID, redirecionar WhatsApp e atualizar notificações
            const nome = document.getElementById('resNome').value.trim();
            const email = document.getElementById('resEmail').value.trim();
            if (!nome || !email) {
                alert('Preencha nome e e-mail para reservar!');
                return;
            }
            // Detecta se é hospedagem/frota ou passeio/evento
            let isPasseio = false;
            if (Array.isArray(a.tipos) && a.tipos.includes('passeio')) {
                isPasseio = true;
            } else if (a.data_evento) {
                isPasseio = true;
            }
            let payload;
            if (!isPasseio) {
                payload = {
                    nome_cliente: nome,
                    email_cliente: email,
                    quarto: a.quarto || a.titulo || a.id,
                    anuncio_id: a.id
                };
            } else {
                payload = {
                    nome_cliente: nome,
                    email_cliente: email,
                    anuncio_id: a.id,
                    quantidade_pessoas: 1
                };
            }
            fetch('/api/v1/reservas/', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            }).then(async (r) => {
                if (r.ok) {
                    const data = await r.json().catch(()=>null);
                    try {
                        if (data && data.id) {
                            localStorage.setItem('ultima_reserva_id', String(data.id));
                        }
                    } catch {}
                    // Fecha modal
                    const modal = bootstrap.Modal.getInstance(document.getElementById('modalOferta'));
                    modal?.hide();
                    if (typeof atualizarAlertaReserva === 'function') atualizarAlertaReserva();
                    if (typeof atualizarBadgeNotificacoes === 'function') atualizarBadgeNotificacoes();
                    if (typeof carregarNotificacoes === 'function') {
                        const notifModal = document.getElementById('modalNotificacoes');
                        if (notifModal && notifModal.classList.contains('show')) carregarNotificacoes();
                    }
                    // Redireciona para WhatsApp
                    const linkWhatsapp = (data && data.link_whatsapp) ? data.link_whatsapp : (a.link_contato || null);
                    if (linkWhatsapp) {
                        window.open(linkWhatsapp, '_blank');
                    }
                } else {
                    let msg = 'Falha ao solicitar';
                    try {
                        const t = await r.text();
                        if (t) msg = t;
                    } catch {}
                    alert(msg);
                }
            }).catch(()=> alert('Erro de rede ao solicitar.'));
        };
        // Abre o modal apenas via JS
        console.log('[DEBUG] Abrindo modalOferta via bootstrap.Modal');
        const modal = new bootstrap.Modal(modalEl);
        modal.show();
    }
});

async function carregarHospedagens() {
    const lista = document.getElementById('anunciosHospedagem');
    if (!lista) return;
    lista.innerHTML = '<div class="text-center text-muted">Carregando...</div>';
    try {
        const resp = await fetch('/api/v1/anuncios/hospedagens');
        const arr = await resp.json();
        if (!Array.isArray(arr) || arr.length === 0) {
            lista.innerHTML = '<div class="alert alert-info">Nenhuma hospedagem encontrada.</div>';
            return;
        }
        lista.innerHTML = arr.map(cardHospedagem).join('');
    } catch {
        lista.innerHTML = '<div class="alert alert-danger">Erro ao carregar hospedagens.</div>';
    }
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

async function carregarGuiasEventos() {
    const lista = document.getElementById('cardsEventosPublicos');
    if (!lista) return;
    lista.innerHTML = '<div class="text-center text-muted">Carregando...</div>';
    try {
        const resp = await fetch('/api/v1/anuncios/guias');
        const arr = await resp.json();
        if (!Array.isArray(arr) || arr.length === 0) {
            lista.innerHTML = '<div class="alert alert-info">Nenhum evento ou guia encontrado.</div>';
            return;
        }
        // Outros anúncios removidos do dashboard
        // const outros = arr.filter(a => ['passeio','viagem','evento'].some(tipo => (tiposSelecionados.length === 0 || tiposSelecionados.includes(tipo)) && temTipo(a, tipo)));
        // if (document.getElementById('listaAnuncios')) document.getElementById('listaAnuncios').innerHTML = outros.map(cardAnuncio).join('');
        lista.innerHTML = arr.map(cardGuiaEvento).join('');
    } catch {
        lista.innerHTML = '<div class="alert alert-danger">Erro ao carregar eventos/gias.</div>';
    }
}

document.addEventListener('DOMContentLoaded', function() {
        carregarHospedagens();
        carregarFrotistas();
        carregarGuiasEventos();
        // Filtros Hospedagens
        // Atualiza dashboard ao receber mensagem de outro frame/aba
        window.addEventListener('message', function(event) {
            if (event.data && event.data.action === "atualizarDashboardCliente") {
                carregarHospedagens();
                carregarFrotistas();
                carregarGuiasEventos();
            }
        });
    const formHosp = document.getElementById('formFiltroHospedagens');
    if (formHosp) {
        formHosp.addEventListener('submit', async function(e) {
            e.preventDefault();
            const titulo = document.getElementById('filtroHospedagemTitulo').value.toLowerCase();
            const local = document.getElementById('filtroHospedagemLocal').value.toLowerCase();
            const precoMin = parseFloat(document.getElementById('filtroHospedagemPrecoMin').value) || 0;
            const precoMax = parseFloat(document.getElementById('filtroHospedagemPrecoMax').value) || Infinity;
            const lista = document.getElementById('anunciosHospedagem');
            lista.innerHTML = '<div class="text-center text-muted">Carregando...</div>';
            try {
                const resp = await fetch('/api/v1/anuncios/hospedagens');
                let arr = await resp.json();
                arr = arr.filter(a =>
                    (!titulo || (a.titulo && a.titulo.toLowerCase().includes(titulo)) || (a.quarto && a.quarto.toLowerCase().includes(titulo))) &&
                    (!local || (a.localidade && a.localidade.toLowerCase().includes(local))) &&
                    (a.valor >= precoMin && a.valor <= precoMax)
                );
                if (!arr.length) {
                    lista.innerHTML = '<div class="alert alert-info">Nenhuma hospedagem encontrada.</div>';
                    return;
                }
                lista.innerHTML = arr.map(cardHospedagem).join('');
            } catch {
                lista.innerHTML = '<div class="alert alert-danger">Erro ao carregar hospedagens.</div>';
            }
        });
    }

    // Filtros Frotistas
    const formFrota = document.getElementById('formFiltroFrotistas');
    if (formFrota) {
        formFrota.addEventListener('submit', async function(e) {
            e.preventDefault();
            const titulo = document.getElementById('filtroFrotaTitulo').value.toLowerCase();
            const local = document.getElementById('filtroFrotaLocal').value.toLowerCase();
            const precoMin = parseFloat(document.getElementById('filtroFrotaPrecoMin').value) || 0;
            const precoMax = parseFloat(document.getElementById('filtroFrotaPrecoMax').value) || Infinity;
            const lista = document.getElementById('listaFrotistas');
            lista.innerHTML = '<div class="text-center text-muted">Carregando...</div>';
            try {
                const resp = await fetch('/api/v1/anuncios/frotistas');
                let arr = await resp.json();
                arr = arr.filter(a =>
                    (!titulo || (a.modelo && a.modelo.toLowerCase().includes(titulo)) || (a.titulo && a.titulo.toLowerCase().includes(titulo))) &&
                    (!local || (a.localidade && a.localidade.toLowerCase().includes(local))) &&
                    (a.valor >= precoMin && a.valor <= precoMax)
                );
                if (!arr.length) {
                    lista.innerHTML = '<div class="alert alert-info">Nenhuma frota encontrada.</div>';
                    return;
                }
                lista.innerHTML = arr.map(cardFrotista).join('');
            } catch {
                lista.innerHTML = '<div class="alert alert-danger">Erro ao carregar frotistas.</div>';
            }
        });
    }

    // Filtros Guias/Eventos
    const formGuia = document.getElementById('formFiltroGuiasEventos');
    if (formGuia) {
        formGuia.addEventListener('submit', async function(e) {
            e.preventDefault();
            const titulo = document.getElementById('filtroGuiaTitulo').value.toLowerCase();
            const local = document.getElementById('filtroGuiaLocal').value.toLowerCase();
            const precoMin = parseFloat(document.getElementById('filtroGuiaPrecoMin').value) || 0;
            const precoMax = parseFloat(document.getElementById('filtroGuiaPrecoMax').value) || Infinity;
            const lista = document.getElementById('cardsEventosPublicos');
            lista.innerHTML = '<div class="text-center text-muted">Carregando...</div>';
            try {
                const resp = await fetch('/api/v1/anuncios/guias');
                let arr = await resp.json();
                arr = arr.filter(a =>
                    (!titulo || (a.titulo && a.titulo.toLowerCase().includes(titulo))) &&
                    (!local || (a.localidade && a.localidade.toLowerCase().includes(local))) &&
                    (a.valor >= precoMin && a.valor <= precoMax)
                );
                if (!arr.length) {
                    lista.innerHTML = '<div class="alert alert-info">Nenhum evento ou guia encontrado.</div>';
                    return;
                }
                lista.innerHTML = arr.map(cardGuiaEvento).join('');
            } catch {
                lista.innerHTML = '<div class="alert alert-danger">Erro ao carregar eventos/gias.</div>';
            }
        });
    }
});
