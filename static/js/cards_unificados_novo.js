document.addEventListener('click', function(e) {
    if (e.target && e.target.matches('button[data-bs-toggle="modal"][data-bs-target="#modalOferta"]')) {
        const id = e.target.getAttribute('data-id');
        console.log('Clique no botão Ver Oferta, ID:', id);
        
        // Primeiro, verifica se o modal existe na página
        const modalElement = document.getElementById('modalOferta');
        if (!modalElement) {
            console.error('Modal #modalOferta não encontrado na página!');
            return;
        }
        
        // Buscar o anúncio pelo id (deve estar disponível no contexto global, ex: window.anuncios)
        let anuncio = null;
        if (window.anuncios && Array.isArray(window.anuncios)) {
            anuncio = window.anuncios.find(a => a.id == id);
            console.log('Anúncio encontrado:', anuncio ? 'Sim' : 'Não');
        } else {
            console.error('window.anuncios não está definido ou não é um array');
        }
        
        if (anuncio) {
            // Usar a função global window.preencherModalOferta
            if (typeof window.preencherModalOferta === 'function') {
                window.preencherModalOferta(anuncio);
            } else {
                console.error('Função preencherModalOferta não encontrada');
            }
            
            try {
                // Certifica-se que o Bootstrap está disponível
                if (typeof bootstrap === 'undefined') {
                    console.error('Bootstrap não está carregado');
                    return;
                }
                
                const modal = new bootstrap.Modal(modalElement);
                modal.show();
            } catch (error) {
                console.error('Erro ao abrir modal:', error);
            }
        }
    }
});
// Funções de renderização de cards unificados para hospedagens, guias, frotistas e passeios
// Função global para preencher o modal de oferta
if (typeof window.preencherModalOferta !== 'function') {
    window.preencherModalOferta = function(a) {
        if (!document.getElementById('modalOferta')) return;
        console.log('Preenchendo modal com anúncio:', a);

        // Título, tipo, descrição, local
        if (document.getElementById('ofertaTitulo')) {
            document.getElementById('ofertaTitulo').textContent = a.titulo || a.quarto || a.modelo || a.nome || 'Anúncio';
            // Exibir nota/avaliação se existir
            if (a.nota !== null && a.nota !== undefined && document.getElementById('ofertaTitulo').nextElementSibling && document.getElementById('ofertaTitulo').nextElementSibling.classList.contains('ofertaNota')) {
                document.getElementById('ofertaTitulo').nextElementSibling.innerHTML = `<span class='badge bg-success ofertaNota'><i class='fas fa-star'></i> ${parseFloat(a.nota).toFixed(1)}</span>`;
            } else if (a.nota !== null && a.nota !== undefined) {
                // Se não existir, cria logo abaixo do título
                const notaSpan = document.createElement('span');
                notaSpan.className = 'badge bg-success ofertaNota ms-2';
                notaSpan.innerHTML = `<i class='fas fa-star'></i> ${parseFloat(a.nota).toFixed(1)}`;
                document.getElementById('ofertaTitulo').after(notaSpan);
            }
        }
        if (document.getElementById('ofertaTipo')) document.getElementById('ofertaTipo').textContent = a.tipo_evento || a.tipo || (a.modelo ? 'Frotista' : '');
        if (document.getElementById('ofertaDesc')) document.getElementById('ofertaDesc').textContent = a.descricao || '';
        if (document.getElementById('ofertaLocal')) document.getElementById('ofertaLocal').innerHTML = `<i class='fas fa-map-marker-alt'></i> ${a.localidade || a.local || a.cidade || ''}`;

        // Imagens para o Swiper
        if (document.getElementById('swiperOferta')) {
            const swiperWrapper = document.querySelector('#swiperOferta .swiper-wrapper');
            if (swiperWrapper) {
                swiperWrapper.innerHTML = '';
                let imagensParaMostrar = [];
                if (a.imagens && Array.isArray(a.imagens) && a.imagens.length > 0) {
                    imagensParaMostrar = a.imagens;
                } else if (a.imagem_principal) {
                    imagensParaMostrar = [a.imagem_principal];
                } else if (a.imagem) {
                    imagensParaMostrar = [a.imagem];
                } else {
                    imagensParaMostrar = ['/static/images/image.png'];
                }
                imagensParaMostrar.forEach((img, index) => {
                    const imgSrc = img ? (img.startsWith('/') || img.startsWith('http') ? img : '/' + img) : '/static/images/image.png';
                    const slide = document.createElement('div');
                    slide.className = 'swiper-slide';
                    const imgElement = document.createElement('img');
                    imgElement.src = imgSrc;
                    imgElement.alt = `Imagem ${index + 1}`;
                    imgElement.className = 'img-fluid w-100 h-100';
                    imgElement.style.objectFit = 'cover';
                    slide.appendChild(imgElement);
                    swiperWrapper.appendChild(slide);
                });
            }
        }

        // Valor
        if (document.getElementById('ofertaValor')) document.getElementById('ofertaValor').textContent = a.valor ? `R$ ${parseFloat(a.valor).toFixed(2)}` : (a.preco ? `R$ ${parseFloat(a.preco).toFixed(2)}` : '-');
        // Benefícios
        if (document.getElementById('ofertaBeneficios')) document.getElementById('ofertaBeneficios').innerHTML = Array.isArray(a.beneficios) ? a.beneficios.map(window.chip).join('') : '';
        // Autor
        if (document.getElementById('ofertaAutor')) document.getElementById('ofertaAutor').textContent = a.guia_nome || a.autor_nome || a.usuario_nome || a.nome_usuario || a.nome || '';
        // ID do anúncio para reserva
        if (document.getElementById('reservaAnuncioId')) document.getElementById('reservaAnuncioId').value = a.id;
    // Limpar campos do modal
    if (document.getElementById('nomeCliente')) document.getElementById('nomeCliente').value = '';
    if (document.getElementById('contatoCliente')) document.getElementById('contatoCliente').value = '';
    if (document.getElementById('checkinCliente')) document.getElementById('checkinCliente').value = '';
    if (document.getElementById('checkoutCliente')) document.getElementById('checkoutCliente').value = '';
    if (document.getElementById('msgReservaOferta')) document.getElementById('msgReservaOferta').innerHTML = '';

        // Inicializar o Swiper quando o modal estiver completamente visível
        document.getElementById('modalOferta').addEventListener('shown.bs.modal', function () {
            if (window.Swiper) {
                setTimeout(() => {
                    new Swiper('#swiperOferta', {
                        slidesPerView: 1,
                        navigation: { nextEl: '#swiperOferta .swiper-button-next', prevEl: '#swiperOferta .swiper-button-prev' },
                        pagination: { el: '#swiperOferta .swiper-pagination', clickable: true },
                        loop: true
                    });
                }, 300);
            }
        }, { once: true });

        // Adicionar listener para o botão Reservar
        const btnReservar = document.getElementById('btnReservarOferta');
        if (btnReservar) {
            btnReservar.onclick = function() {
                const anuncioId = document.getElementById('reservaAnuncioId').value;
                const nomeCliente = document.getElementById('nomeCliente').value;
                const contatoCliente = document.getElementById('contatoCliente').value;
                const checkin = document.getElementById('checkinCliente') ? document.getElementById('checkinCliente').value : '';
                const checkout = document.getElementById('checkoutCliente') ? document.getElementById('checkoutCliente').value : '';
                const observacoes = document.getElementById('observacoesCliente') ? document.getElementById('observacoesCliente').value : '';
                if (!nomeCliente || !contatoCliente || !checkin || !checkout) {
                    document.getElementById('msgReservaOferta').innerHTML = '<span class="text-danger">Preencha todos os campos!</span>';
                    return;
                }
                // Enviar reserva via AJAX
                fetch('/api/reservar', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ anuncio_id: anuncioId, nome: nomeCliente, contato: contatoCliente, checkin: checkin, checkout: checkout, observacoes: observacoes })
                })
                .then(res => res.json())
                .then(data => {
                    if (data.sucesso) {
                        document.getElementById('msgReservaOferta').innerHTML = '<span class="text-success">Reserva realizada com sucesso!</span>';
                        // Atualizar tabela de interações dos clientes automaticamente
                        const tabelaInteracoes = document.getElementById('tabelaInteracoesClientes');
                        if (tabelaInteracoes) {
                            fetch('/api/reservas')
                                .then(res => res.json())
                                .then(reservas => {
                                    const tbody = tabelaInteracoes.querySelector('tbody');
                                    if (tbody) tbody.innerHTML = '';
                                    reservas.forEach(r => {
                                        const tr = document.createElement('tr');
                                        tr.innerHTML = `
                                            <td>${r.id}</td>
                                            <td>${r.anuncio_titulo}</td>
                                            <td>${r.nome_cliente}</td>
                                            <td>${r.contato_cliente}</td>
                                            <td>${r.status}</td>
                                        `;
                                        if (tbody) tbody.appendChild(tr);
                                    });
                                });
                        }
                    } else {
                        document.getElementById('msgReservaOferta').innerHTML = `<span class="text-danger">${data.mensagem || 'Erro ao reservar.'}</span>`;
                    }
                })
                .catch(() => {
                    document.getElementById('msgReservaOferta').innerHTML = '<span class="text-danger">Erro ao reservar.</span>';
                });
            };
        }
    }
}

function chip(texto){
    return `<span class="badge rounded-pill text-bg-light border me-1">${texto}</span>`;
}

function cardHospedagem(a){
    const img = a.imagem_principal ? a.imagem_principal : '/static/images/image.png';
    const titulo = a.titulo || a.quarto;
    const nota = (a.nota !== null && a.nota !== undefined) ? `<span class='badge bg-success'><i class='fas fa-star'></i> ${parseFloat(a.nota).toFixed(1)}</span>` : '';
    const beneficios = Array.isArray(a.beneficios) ? a.beneficios.slice(0,4).map(chip).join('') : '';
    const link = a.link_contato || '#';
    const loc = a.localidade ? `<small class='text-muted'><i class='fas fa-map-marker-alt'></i> ${a.localidade}</small>` : '';
    return `<div class='col-lg-4 col-md-6 mb-4'>
        <div class='card h-100 shadow-sm card-anuncio-unificado'>
            <div class='swiper-container card-swiper'>
                <div class='swiper-wrapper'>
                    ${(a.imagens && Array.isArray(a.imagens) && a.imagens.length > 0 ? a.imagens : [img]).map(imgUrl => `
                        <div class='swiper-slide'><img src='${imgUrl}' class='card-img-top' alt='${titulo}' style='height:200px;object-fit:cover;border-radius:18px 18px 0 0;'></div>
                    `).join('')}
                </div>
                <div class='swiper-pagination'></div>
                <div class='swiper-button-next'></div>
                <div class='swiper-button-prev'></div>
            </div>
            <div class='card-body d-flex flex-column'>
                <div class='d-flex justify-content-between align-items-start'>
                    <h5 class='card-title mb-1'>${titulo}</h5>
                    ${nota}
                </div>
                ${loc}
                <p class='card-text mt-2'>${a.descricao || ''}</p>
                <div class='mb-2'>${beneficios}</div>
                <div class='mt-auto d-flex justify-content-between align-items-center'>
                    <strong class='text-primary fs-5'>R$ ${parseFloat(a.valor).toFixed(2)}</strong>
                    <a class='btn btn-outline-success me-2' href='${link}' target='_blank'>Contato</a>
                    <button class='btn btn-primary' data-bs-toggle='modal' data-id='${a.id}' data-bs-target='#modalOferta'>Ver Oferta</button>
                </div>
            </div>
        </div>
    </div>`;
}

function cardGuia(a){
    const img = Array.isArray(a.imagens) && a.imagens.length > 0 ? a.imagens[0] : '/static/images/image.png';
    const beneficios = Array.isArray(a.beneficios) ? a.beneficios.map(chip).join('') : '';
    const autor = a.guia_nome ? a.guia_nome : (a.guia_id ? `Publicado por usuário ${a.guia_id}` : 'Publicado por Usuário Anônimo');
    const avatar = (!a.guia_nome || a.guia_nome === 'Usuário Anônimo') ? `<span class='me-1'><i class="fas fa-user-circle fa-lg text-secondary"></i></span>` : '';
    return `
    <div class='col-lg-4 col-md-6 mb-4'>
        <div class='card h-100 shadow-sm card-anuncio-unificado'>
            <div class='swiper-container card-swiper'>
                <div class='swiper-wrapper'>
                    ${(a.imagens && Array.isArray(a.imagens) && a.imagens.length > 0 ? a.imagens : [img]).map(imgUrl => `
                        <div class='swiper-slide'><img src='${imgUrl}' class='card-img-top' alt='${a.titulo}' style='height:200px;object-fit:cover;border-radius:18px 18px 0 0;'></div>
                    `).join('')}
                </div>
                <div class='swiper-pagination'></div>
                <div class='swiper-button-next'></div>
                <div class='swiper-button-prev'></div>
            </div>
            <div class='card-body d-flex flex-column'>
                <h5 class='card-title mb-1'>${a.titulo}</h5>
                <div class='mb-1'><small class='text-muted'>${avatar}${autor}</small></div>
                <div><span class='badge bg-info'>${a.tipo_evento || ''}</span></div>
                <div class='mb-1'><small class='text-muted'><i class='fas fa-map-marker-alt'></i> ${a.local || ''}</small></div>
                <p class='card-text mt-2'>${a.descricao || ''}</p>
                <div class='mb-2'>${beneficios}</div>
                <div class='mt-auto d-flex justify-content-between align-items-center'>
                    <strong class='text-primary fs-5'>R$ ${a.preco ? parseFloat(a.preco).toFixed(2) : '-'} </strong>
                    <a class='btn btn-outline-success me-2' href='${a.link_contato || '#'}' target='_blank'>Contato</a>
                    <button class='btn btn-primary' data-bs-toggle='modal' data-id='${a.id}' data-bs-target='#modalOferta'>Ver Oferta</button>
                </div>
            </div>
        </div>
    </div>`;
}

function cardFrotista(a){
    const img = a.imagem_principal ? a.imagem_principal : '/static/images/image.png';
    const titulo = a.modelo || a.titulo || a.nome || 'Frota';
    const cidade = a.localidade ? `<small class='text-muted'><i class='fas fa-map-marker-alt'></i> ${a.localidade}</small>` : '';
    const nota = (a.nota !== null && a.nota !== undefined) ? `<span class='badge bg-success'><i class='fas fa-star'></i> ${parseFloat(a.nota).toFixed(1)}</span>` : '';
    const beneficios = Array.isArray(a.beneficios) ? a.beneficios.slice(0,4).map(b => `<span class='badge rounded-pill bg-light border me-1'><i class='fas fa-check-circle text-success'></i> ${b}</span>`).join('') : '';
    const link = a.link_contato || '#';
    const detalhesModelo = a.modelo ? `<div class='mb-1'><span class='badge bg-secondary'><i class="fas fa-info-circle"></i> Modelo: ${a.modelo}</span></div>` : '';
    return `
    <div class='col-lg-4 col-md-6 mb-4'>
        <div class='card h-100 border-info shadow-sm card-anuncio-unificado'>
            <div class='position-absolute top-0 end-0 m-2'><span class='badge bg-info text-dark'><i class="fas fa-car"></i> ${titulo}</span></div>
            <div class='swiper-container card-swiper'>
                <div class='swiper-wrapper'>
                    ${(a.imagens && Array.isArray(a.imagens) && a.imagens.length > 0 ? a.imagens : [img]).map(imgUrl => `
                        <div class='swiper-slide'><img src='${imgUrl}' class='card-img-top' alt='${titulo}' style='height:200px;object-fit:cover;border-radius:18px 18px 0 0;'></div>
                    `).join('')}
                </div>
                <div class='swiper-pagination'></div>
                <div class='swiper-button-next'></div>
                <div class='swiper-button-prev'></div>
            </div>
            <div class='card-body d-flex flex-column'>
                <div class='d-flex justify-content-between align-items-start'>
                    <h5 class='card-title mb-1 text-info'><i class="fas fa-car"></i> ${titulo}</h5>
                    ${nota}
                </div>
                ${cidade}
                ${detalhesModelo}
                <p class='card-text mt-2'>${a.descricao || ''}</p>
                <div class='mb-2'>${beneficios}</div>
                <div class='mt-auto d-flex justify-content-between align-items-center'>
                    <strong class='text-primary fs-5'>R$ ${parseFloat(a.valor).toFixed(2)}</strong>
                    <a class='btn btn-outline-success me-2' href='${link}' target='_blank'>Contato</a>
                    <button class='btn btn-primary' data-bs-toggle='modal' data-id='${a.id}' data-bs-target='#modalOferta'>Ver Oferta</button>
                </div>
            </div>
        </div>
    </div>`;
}

// Exporte para uso global
window.cardHospedagem = cardHospedagem;
window.cardGuia = cardGuia;
window.cardFrotista = cardFrotista;
window.chip = chip;

// Exibir reservas na tabela de Interações dos Clientes (dashboard hóspede)
document.addEventListener('DOMContentLoaded', function() {
    const tabelaInteracoes = document.getElementById('tabelaInteracoesClientes');
    if (tabelaInteracoes) {
        fetch('/api/reservas')
            .then(res => res.json())
            .then(reservas => {
                const tbody = tabelaInteracoes.querySelector('tbody');
                if (tbody) tbody.innerHTML = '';
                reservas.forEach(r => {
                    const tr = document.createElement('tr');
                    tr.innerHTML = `
                        <td>${r.id}</td>
                        <td>${r.anuncio_titulo}</td>
                        <td>${r.nome_cliente}</td>
                        <td>${r.contato_cliente}</td>
                        <td>${r.status}</td>
                    `;
                    if (tbody) tbody.appendChild(tr);
                });
            });
    }
});
