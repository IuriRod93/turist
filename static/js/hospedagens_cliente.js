// JS para página de hospedagens do cliente

function cardHospedagem(a) {
    // Lógica melhorada para encontrar a imagem
    let img = '/static/images/image.png';
    
    if (a.imagem_principal) {
        img = a.imagem_principal;
    } else if (Array.isArray(a.imagens) && a.imagens.length > 0) {
        img = a.imagens[0];
    } else if (a.imagem) {
        img = a.imagem;
    }
    
    // Garantir que a URL comece com / ou http
    if (img && !img.startsWith('/') && !img.startsWith('http')) {
        img = '/' + img;
    }
    
    const titulo = a.titulo || a.quarto || a.nome || 'Hospedagem';
    const cidade = a.localidade || a.cidade || a.local ? `<small class="text-muted"><i class='fas fa-map-marker-alt'></i> ${a.localidade || a.cidade || a.local}</small>` : '';
    const nota = (a.nota !== null && a.nota !== undefined) ? `<span class='badge bg-success'><i class='fas fa-star'></i> ${parseFloat(a.nota).toFixed(1)}</span>` : '';
    const beneficios = Array.isArray(a.beneficios) ? a.beneficios.slice(0,4).map(b => `<span class='badge rounded-pill text-bg-light border me-1'>${b}</span>`).join('') : '';
    const link = a.link_contato || '#';
    
    return `
    <div class='col-md-4 mb-4'>
        <div class='card h-100 shadow-sm'>
            <img src='${img}' class='card-img-top' alt='${titulo}' style='object-fit:cover; height:220px;' onerror="this.onerror=null; this.src='/static/images/image.png';">
            <div class='card-body d-flex flex-column'>
                <div class='d-flex justify-content-between align-items-start'>
                    <h5 class='card-title mb-1 fw-bold'>${titulo}</h5>
                    ${nota}
                </div>
                ${cidade}
                <p class='card-text mt-2'>${a.descricao || ''}</p>
                <div class='mb-2'>${beneficios}</div>
                <div class='mt-auto d-flex justify-content-between align-items-center'>
                    <strong class='text-primary fs-5'>R$ ${parseFloat(a.valor || a.preco || 0).toFixed(2)}</strong>
                    <div>
                        <a class='btn btn-outline-success me-1' href='${link}' target='_blank'>Contato</a>
                        <button class='btn btn-warning btnVerOferta' data-id='${a.id}'>Ver oferta</button>
                    </div>
                </div>
            </div>
        </div>
    </div>
    `;
}

async function carregarHospedagens() {
    const lista = document.getElementById('listaHospedagens');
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

document.addEventListener('DOMContentLoaded', function() {
    carregarHospedagens();
    
    // Função para enviar notificações para o dashboard do hóspede
    async function enviarNotificacaoReserva(reservaData) {
        console.log('Enviando notificação para o dashboard:', reservaData);
        
        // Se estiver no localStorage, vamos exibir uma notificação toast
        if (window.localStorage && window.localStorage.getItem('notificacaoEnviada') === reservaData.id) {
            console.log('Notificação já enviada anteriormente para esta reserva');
            return;
        }
        
        // Armazenar no localStorage que já enviamos esta notificação
        if (window.localStorage) {
            window.localStorage.setItem('notificacaoEnviada', reservaData.id);
        }
        
        // Mostrar toast de notificação
        const toastContainer = document.querySelector('.toast-container');
        if (!toastContainer) {
            const newToastContainer = document.createElement('div');
            newToastContainer.className = 'toast-container position-fixed bottom-0 end-0 p-3';
            document.body.appendChild(newToastContainer);
        }
        
        const toastId = `toast-${Date.now()}`;
        const toastHTML = `
            <div class="toast show" id="${toastId}" role="alert" aria-live="assertive" aria-atomic="true">
                <div class="toast-header bg-primary text-white">
                    <strong class="me-auto"><i class="fas fa-bell"></i> Nova Reserva</strong>
                    <small>${new Date().toLocaleTimeString()}</small>
                    <button type="button" class="btn-close btn-close-white" data-bs-dismiss="toast" aria-label="Close"></button>
                </div>
                <div class="toast-body">
                    <p>Reserva realizada com sucesso!</p>
                    <p>Uma notificação foi enviada para o hospedeiro.</p>
                </div>
            </div>
        `;
        
        const container = document.querySelector('.toast-container');
        container.insertAdjacentHTML('beforeend', toastHTML);
        
        setTimeout(() => {
            const toastEl = document.getElementById(toastId);
            if (toastEl) {
                const bsToast = new bootstrap.Toast(toastEl);
                bsToast.hide();
            }
        }, 5000);
    }
    
    // Tornamos a função disponível globalmente
    window.enviarNotificacaoReserva = enviarNotificacaoReserva;
    
    // Adiciona o HTML do modal ao final do body
    const modalHospHtml = `
    <div class="modal fade" id="modalOfertaHosp" tabindex="-1" aria-hidden="true">
        <div class="modal-dialog modal-lg modal-dialog-centered">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title">Oferta</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Fechar"></button>
                </div>
                <div class="modal-body">
                    <div class="row g-3">
                        <div class="col-md-6">
                            <div class="swiper" id="swiperOfertaHosp">
                                <div class="swiper-wrapper" id="swiperWrapperHosp"></div>
                                <div class="swiper-pagination"></div>
                                <div class="swiper-button-prev"></div>
                                <div class="swiper-button-next"></div>
                            </div>
                        </div>
                        <div class="col-md-6">
                            <h5 id="ofertaTituloHosp"></h5>
                            <div class="mb-1"><span id="ofertaNotaHosp" class="badge bg-success"></span> <small id="ofertaLocalHosp"></small></div>
                            <p id="ofertaDescHosp" class="mb-2"></p>
                            <div id="ofertaBeneficiosHosp" class="mb-2"></div>
                            <div class="d-flex justify-content-between align-items-center">
                                <strong class="text-primary fs-4" id="ofertaPrecoHosp"></strong>
                                <a id="ofertaContatoHosp" class="btn btn-outline-success" target="_blank"><i class="fab fa-whatsapp"></i> Contato</a>
                            </div>
                            <hr>
                            <div class="mb-2"><strong>Solicitar reserva</strong></div>
                            <div class="row g-2">
                                <div class="col-12"><input class="form-control" id="resNomeHosp" placeholder="Seu nome"></div>
                                <div class="col-12"><input class="form-control" id="resEmailHosp" placeholder="Seu e-mail" type="email"></div>
                                <div class="col-6"><input class="form-control" id="resEntradaHosp" type="date"></div>
                                <div class="col-6"><input class="form-control" id="resSaidaHosp" type="date"></div>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="modal-footer">
                    <button class="btn btn-secondary" data-bs-dismiss="modal">Fechar</button>
                    <button class="btn btn-primary" id="btnReservarOfertaHosp">Reservar</button>
                </div>
            </div>
        </div>
    </div>`;
    
    // Adiciona o modal ao body se ele ainda não existir
    if (!document.getElementById('modalOfertaHosp')) {
        document.body.insertAdjacentHTML('beforeend', modalHospHtml);
    }
    
    // Setup do Swiper e ações do modal
    let swiperHospInst;
    let anuncioHospAtual = null;
    const modalHospEl = document.getElementById('modalOfertaHosp');
    
    if (modalHospEl) {
        // Evento quando o modal é aberto
        modalHospEl.addEventListener('show.bs.modal', async (ev) => {
            const btn = ev.relatedTarget;
            const id = btn?.dataset?.id;
            
            if (!id) return;
            console.log(`Carregando anúncio ${id} para o modal...`);
            
            try {
                const resp = await fetch(`/api/v1/anuncios/${id}`);
                if (!resp.ok) {
                    console.error(`Erro ao buscar anúncio: ${resp.status}`);
                    return;
                }
                
                const a = await resp.json();
                console.log('Dados do anúncio:', a);
                anuncioHospAtual = a;
                
                // Encontrar a melhor imagem
                let imagens = [];
                if (Array.isArray(a.imagens) && a.imagens.length > 0) {
                    imagens = [...a.imagens];
                } 
                if (a.imagem_principal && !imagens.includes(a.imagem_principal)) {
                    imagens.unshift(a.imagem_principal);
                }
                if (a.imagem && !imagens.includes(a.imagem)) {
                    imagens.push(a.imagem);
                }
                
                // Configurar conteúdo do modal
                document.getElementById('ofertaTituloHosp').textContent = a.titulo || a.quarto || a.nome || 'Hospedagem';
                document.getElementById('ofertaDescHosp').textContent = a.descricao || '';
                document.getElementById('ofertaLocalHosp').textContent = a.localidade || a.cidade || a.local ? `• ${a.localidade || a.cidade || a.local}` : '';
                document.getElementById('ofertaPrecoHosp').textContent = `R$ ${parseFloat(a.valor || a.preco || 0).toFixed(2)}`;
                
                // Nota
                const notaEl = document.getElementById('ofertaNotaHosp');
                if (a.nota != null && a.nota !== undefined) {
                    notaEl.textContent = `★ ${parseFloat(a.nota).toFixed(1)}`;
                    notaEl.style.display = '';
                } else {
                    notaEl.style.display = 'none';
                }
                
                // Benefícios
                const benef = Array.isArray(a.beneficios) ? a.beneficios.map(b => 
                    `<span class='badge rounded-pill text-bg-light border me-1'>${b}</span>`
                ).join('') : '';
                document.getElementById('ofertaBeneficiosHosp').innerHTML = benef;
                
                // Configura o Swiper
                const wrap = document.getElementById('swiperWrapperHosp');
                if (imagens.length > 0) {
                    wrap.innerHTML = imagens.map(src => {
                        // Garantir que a URL comece com / ou http
                        if (src && !src.startsWith('/') && !src.startsWith('http')) {
                            src = '/' + src;
                        }
                        return `<div class='swiper-slide'>
                            <img src='${src}' class='w-100 rounded' alt='Imagem do anúncio' 
                                 onerror="this.onerror=null; this.src='/static/images/image.png';">
                        </div>`;
                    }).join('');
                } else {
                    wrap.innerHTML = `<div class='swiper-slide'>
                        <img src='/static/images/image.png' class='w-100 rounded' alt='Sem imagem'>
                    </div>`;
                }
                
                // Reinicia o Swiper
                if (swiperHospInst) swiperHospInst.destroy(true, true);
                swiperHospInst = new Swiper('#swiperOfertaHosp', {
                    loop: imagens.length > 1,
                    pagination: { el: '.swiper-pagination' },
                    navigation: { 
                        nextEl: '.swiper-button-next', 
                        prevEl: '.swiper-button-prev' 
                    }
                });
                
                // Link de contato
                const link = a.link_contato || a.contato || '#';
                const contatoEl = document.getElementById('ofertaContatoHosp');
                contatoEl.href = link;
                contatoEl.style.display = link && link !== '#' ? '' : 'none';
                
            } catch (err) {
                console.error('Erro ao processar modal:', err);
            }
        });
        
        // Evento para o botão de reserva
        const btnReservar = document.getElementById('btnReservarOfertaHosp');
        if (btnReservar) {
            btnReservar.addEventListener('click', async () => {
                const a = anuncioHospAtual;
                if (!a) return;
                
                const nome = document.getElementById('resNomeHosp').value.trim();
                const email = document.getElementById('resEmailHosp').value.trim();
                const entrada = document.getElementById('resEntradaHosp').value;
                const saida = document.getElementById('resSaidaHosp').value;
                
                if (!nome || !email || !entrada || !saida) { 
                    alert('Preencha nome, e-mail, entrada e saída.'); 
                    return; 
                }
                
                const quartoStr = a.quarto || a.titulo || a.nome || 'hospedagem';
                
                try {
                    // Mostrar indicador de carregamento
                    btnReservar.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Enviando...';
                    btnReservar.disabled = true;
                    
                    const r = await fetch('/api/v1/reservas/', { 
                        method: 'POST', 
                        headers: {'Content-Type': 'application/json'}, 
                        body: JSON.stringify({ 
                            nome_cliente: nome, 
                            email_cliente: email, 
                            quarto: String(quartoStr),
                            anuncio_id: a.id, 
                            data_entrada: entrada, 
                            data_saida: saida 
                        })
                    });
                    
                    if (r.ok) {
                        const respData = await r.json();
                        console.log('Reserva criada:', respData);
                        
                        // Enviar notificação em tempo real
                        if (window.enviarNotificacaoReserva) {
                            window.enviarNotificacaoReserva(respData.reserva);
                        }
                        
                        // Criar contêiner de toast se não existir
                        if (!document.querySelector('.toast-container')) {
                            const toastContainer = document.createElement('div');
                            toastContainer.className = 'toast-container position-fixed bottom-0 end-0 p-3';
                            document.body.appendChild(toastContainer);
                        }
                        
                        // Mostrar toast de sucesso
                        const toastHTML = `
                            <div class="toast show" role="alert" aria-live="assertive" aria-atomic="true">
                                <div class="toast-header bg-success text-white">
                                    <strong class="me-auto"><i class="fas fa-check-circle"></i> Reserva Realizada</strong>
                                    <small>${new Date().toLocaleTimeString()}</small>
                                    <button type="button" class="btn-close btn-close-white" data-bs-dismiss="toast" aria-label="Close"></button>
                                </div>
                                <div class="toast-body">
                                    <p>Sua solicitação de reserva foi enviada com sucesso!</p>
                                    <p>Uma notificação foi enviada para o hospedeiro.</p>
                                    ${respData.whatsapp ? `<p><a href="${respData.whatsapp}" target="_blank" class="btn btn-sm btn-success"><i class="fab fa-whatsapp"></i> Contatar Agora</a></p>` : ''}
                                </div>
                            </div>
                        `;
                        document.querySelector('.toast-container').insertAdjacentHTML('beforeend', toastHTML);
                        
                        // Fechar o modal
                        const modal = bootstrap.Modal.getInstance(modalHospEl);
                        modal?.hide();
                    } else {
                        const t = await r.text();
                        alert('Falha ao solicitar: ' + t);
                    }
                } catch (err) { 
                    console.error('Erro ao enviar reserva:', err);
                    alert('Erro de rede ao solicitar.'); 
                } finally {
                    // Restaurar o botão
                    btnReservar.innerHTML = 'Reservar';
                    btnReservar.disabled = false;
                }
            });
        }
    }

    // Configuração de filtros e outras funcionalidades
    const opcoesBeneficiosHosp = [
        'Café da manhã', 'Wi-Fi', 'Estacionamento', 'Piscina', 'Academia',
        'Ar-condicionado', 'Pet friendly', 'Acessibilidade', 'Serviço de quarto'
    ];
    
    const contBenHosp = document.getElementById('beneficiosFiltroHosp');
    if (contBenHosp) {
        contBenHosp.innerHTML = opcoesBeneficiosHosp.map((b,i) => `
            <input type="checkbox" class="btn-check" id="benef_f_hosp_${i}" value="${b}">
            <label class="btn btn-outline-secondary btn-sm rounded-pill me-2 mb-2" for="benef_f_hosp_${i}">${b}</label>
        `).join('');
    }
    
    // Configurar botões de filtro
    const btnAplicarFiltro = document.getElementById('btnAplicarFiltroHosp');
    if (btnAplicarFiltro) {
        btnAplicarFiltro.addEventListener('click', carregarHospedagens);
    }
    
    const btnLimparFiltro = document.getElementById('btnLimparFiltroHosp');
    if (btnLimparFiltro) {
        btnLimparFiltro.addEventListener('click', function() {
            const filtroBusca = document.getElementById('filtroBuscaHosp');
            if (filtroBusca) filtroBusca.value = '';
            
            const filtroLocal = document.getElementById('localidadeFiltroHosp');
            if (filtroLocal) filtroLocal.value = '';
            
            const precoMin = document.getElementById('precoMinHosp');
            if (precoMin) precoMin.value = '';
            
            const precoMax = document.getElementById('precoMaxHosp');
            if (precoMax) precoMax.value = '';
            
            const ordenacao = document.getElementById('ordenacaoHosp');
            if (ordenacao) ordenacao.value = 'recent';
            
            const checkboxes = document.querySelectorAll('#beneficiosFiltroHosp input[type="checkbox"]:checked');
            checkboxes.forEach(el => el.checked = false);
            
            carregarHospedagens();
        });
    }
    
    // Carrega lista de localidades para o filtro
    async function popularLocalidades() {
        try {
            const resp = await fetch('/api/v1/anuncios?limit=500&offset=0');
            if (!resp.ok) return;
            
            const data = await resp.json();
            const arr = Array.isArray(data) ? data : [];
            
            // Extrair localidades únicas
            const setLoc = new Set(arr.map(a => (a.localidade || a.cidade || a.local || '').trim()).filter(Boolean));
            
            // Adicionar ao datalist
            const dl = document.getElementById('localidadesDatalistHosp');
            if (dl) {
                dl.innerHTML = Array.from(setLoc).sort().map(l => 
                    `<option value="${l}"></option>`
                ).join('');
            }
        } catch (err) {
            console.error('Erro ao carregar localidades:', err);
        }
    }
    
    // Inicializar localidades
    popularLocalidades();
});
