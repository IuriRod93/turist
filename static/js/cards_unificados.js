// Função para tratar eventos de clique nos botões "Ver Oferta"
document.addEventListener('click', function(e) {
    // Verifica se o elemento clicado é um botão com os atributos corretos
    if (e.target && e.target.matches('button[data-bs-toggle="modal"][data-bs-target="#modalOferta"]')) {
        const id = e.target.getAttribute('data-id');
        console.log('Clique no botão Ver Oferta, ID:', id);
        
        try {
            // Verificar se o modal existe na página
            const modalElement = document.getElementById('modalOferta');
            if (!modalElement) {
                alert('Erro: Modal não encontrado na página. Por favor, atualize a página e tente novamente.');
                console.error('Modal #modalOferta não encontrado na página!');
                return;
            }
            
            // Buscar o anúncio pelo ID em window.anuncios
            let anuncio = null;
            if (window.anuncios && Array.isArray(window.anuncios)) {
                anuncio = window.anuncios.find(a => a.id == id);
                console.log('Anúncio encontrado em window.anuncios:', anuncio ? 'Sim' : 'Não');
            }
            
            // Se não encontrado, tentar buscar via API
            if (!anuncio) {
                console.log('Tentando buscar anúncio via API...');
                // Mostrar loading no modal
                modalElement.querySelector('.modal-title').textContent = 'Carregando...';
                
                // Abrir modal com loading
                const modal = new bootstrap.Modal(modalElement);
                modal.show();
                
                // Buscar dados
                fetch(`/api/v1/anuncios/${id}`)
                    .then(response => {
                        if (!response.ok) throw new Error('Erro ao carregar anúncio');
                        return response.json();
                    })
                    .then(data => {
                        console.log('Anúncio carregado via API:', data);
                        preencherModalOferta(data);
                    })
                    .catch(error => {
                        console.error('Erro ao carregar anúncio:', error);
                        modalElement.querySelector('.modal-body').innerHTML = 
                            '<div class="alert alert-danger">Erro ao carregar dados do anúncio.</div>';
                    });
                return;
            }
            
            if (anuncio) {
                // Preencher dados e abrir modal
                preencherModalOferta(anuncio);
                const modal = new bootstrap.Modal(modalElement);
                modal.show();
            } else {
                alert('Não foi possível encontrar detalhes deste anúncio.');
            }
        } catch (error) {
            console.error('Erro ao processar clique no botão Ver Oferta:', error);
        }
    }
});
// Funções de renderização de cards unificados para hospedagens, guias, frotistas e passeios
// Função global para preencher o modal de oferta
function preencherModalOferta(a) {
    console.log('Preenchendo modal com anúncio:', a);
    
    try {

    // Verificar se o modal existe
    const modalOferta = document.getElementById('modalOferta');
    if (!modalOferta) {
        console.error('Modal #modalOferta não encontrado!');
        return;
    }

    // Preencher título
    const tituloEl = document.getElementById('ofertaTitulo');
    if (tituloEl) {
        tituloEl.textContent = a.titulo || a.quarto || 'Anúncio';
    }

    // Preencher tipo
    const tipoEl = document.getElementById('ofertaTipo');
    if (tipoEl) {
        tipoEl.textContent = a.tipo_evento || a.tipo || '';
    }

    // Preencher descrição
    const descEl = document.getElementById('ofertaDesc');
    if (descEl) {
        descEl.textContent = a.descricao || '';
    }

    // Preencher localidade
    const localEl = document.getElementById('ofertaLocal');
    if (localEl) {
        localEl.innerHTML = `<i class='fas fa-map-marker-alt'></i> ${a.localidade || a.local || a.cidade || ''}`;
    }

    // Tratar imagens para o Swiper
    const swiperContainer = document.getElementById('swiperOferta');
    if (swiperContainer) {
        const swiperWrapper = swiperContainer.querySelector('.swiper-wrapper');
        if (swiperWrapper) {
            // Limpar slides existentes
            swiperWrapper.innerHTML = '';
            
            // Determinar quais imagens mostrar
            let imagensParaMostrar = [];
            
            // Verificar todas as possíveis fontes de imagens
            if (a.imagens && Array.isArray(a.imagens) && a.imagens.length > 0) {
                console.log('Usando array de imagens:', a.imagens);
                imagensParaMostrar = a.imagens;
            } else if (a.imagem_principal) {
                console.log('Usando imagem principal:', a.imagem_principal);
                imagensParaMostrar = [a.imagem_principal];
            } else {
                console.log('Sem imagens, usando imagem padrão');
                imagensParaMostrar = ['/static/images/image.png'];
            }
            
            // Adicionar cada imagem como um slide
            imagensParaMostrar.forEach((img, index) => {
                // Garantir que a URL da imagem seja válida
                let imgSrc = img;
                if (img && !img.startsWith('/') && !img.startsWith('http')) {
                    imgSrc = '/' + img;
                }
                
                // Criar slide
                const slideHtml = `
                    <div class="swiper-slide">
                        <img src="${imgSrc}" alt="Imagem ${index + 1}" class="img-fluid w-100" style="object-fit: cover; height: 300px;">
                    </div>
                `;
                swiperWrapper.innerHTML += slideHtml;
                console.log(`Adicionado slide ${index + 1} com imagem: ${imgSrc}`);
            });
        }
    }

    // Preencher valor
    const valorEl = document.getElementById('ofertaValor');
    if (valorEl) {
        if (a.valor) {
            valorEl.textContent = `R$ ${parseFloat(a.valor).toFixed(2)}`;
        } else if (a.preco) {
            valorEl.textContent = `R$ ${parseFloat(a.preco).toFixed(2)}`;
        } else {
            valorEl.textContent = '-';
        }
    }

    // Preencher benefícios
    const beneficiosEl = document.getElementById('ofertaBeneficios');
    if (beneficiosEl) {
        if (Array.isArray(a.beneficios)) {
            beneficiosEl.innerHTML = a.beneficios.map(b => 
                `<span class="badge rounded-pill text-bg-light border me-1">${b}</span>`
            ).join('');
        } else {
            beneficiosEl.innerHTML = '';
        }
    }

    // Preencher autor
    const autorEl = document.getElementById('ofertaAutor');
    if (autorEl) {
        autorEl.textContent = a.guia_nome || a.autor_nome || a.usuario_nome || a.nome_usuario || '';
    }

    // Preparar formulário
    const idEl = document.getElementById('reservaAnuncioId');
    if (idEl) idEl.value = a.id;
    
    const nomeEl = document.getElementById('nomeCliente');
    if (nomeEl) nomeEl.value = '';
    
    const contatoEl = document.getElementById('contatoCliente');
    if (contatoEl) contatoEl.value = '';
    
    const msgEl = document.getElementById('msgReservaOferta');
    if (msgEl) msgEl.innerHTML = '';
    
    console.log('Modal preenchido com sucesso');
    } catch (error) {
        console.error('Erro ao preencher modal:', error);
    }
}

// Tornar a função global
window.preencherModalOferta = preencherModalOferta;
// Use este arquivo em ambos os dashboards (cliente e hóspede)

function chip(texto){
    return `<span class="badge rounded-pill text-bg-light border me-1">${texto}</span>`;
}

function cardHospedagem(a){
    const img = Array.isArray(a.imagens) && a.imagens.length > 0 ? a.imagens[0] : (a.imagem_principal ? a.imagem_principal : '/static/images/image.png');
    // Exibe cada benefício como chip estilizado
        const beneficios = Array.isArray(a.beneficios)
            ? a.beneficios.map(b => `<span class="badge rounded-pill text-bg-light border me-1">${String(b).replace(/[[\]'"]/g, "").trim()}</span>`).join('')
            : '';
    // Usa o nome real do autor se disponível, senão mostra 'Usuário Anônimo'
    const autor = a.nome_usuario || a.autor_nome || a.usuario_nome || a.guia_nome || a.frotista_nome || 'Usuário Anônimo';
    // Foto/avatar do autor (se disponível)
    const fotoAutor = a.foto_usuario || a.avatar || a.foto_autor || '';
    const avatar = fotoAutor
        ? `<img src='${fotoAutor}' alt='${autor}' class='rounded-circle me-1' style='width:32px;height:32px;object-fit:cover;'>`
        : `<span class='me-1'><i class="fas fa-user-circle fa-lg text-secondary"></i></span>`;
    const perfil = a.perfil || a.tipo_perfil || a.tipo_usuario || a.tipo || '';
    const titulo = a.titulo || a.quarto || a.nome || a.modelo || 'Anúncio';
    const nota = (a.nota !== null && a.nota !== undefined) ? `<span class='badge bg-success'><i class='fas fa-star'></i> ${parseFloat(a.nota).toFixed(1)}</span>` : '';
    const link = a.link_contato || '#';
    const loc = a.localidade || a.local || a.cidade || '';
    const tipo = a.tipo_evento || a.tipo || a.categoria || perfil || 'Anúncio';
    return `
    <div class='col-md-4 mb-4'>
        <div class='card h-100 shadow-sm'>
            <img src='${img}' class='card-img-top' alt='${titulo}'>
            <div class='card-body d-flex flex-column'>
                <h5 class='card-title mb-1'>${titulo}</h5>
                <div class='mb-1 d-flex align-items-center'><small class='text-muted'>${avatar}Publicado por: <b>${autor}</b> <span class='badge bg-secondary ms-2'>${perfil}</span></small></div>
                <div><span class='badge bg-info'>${tipo}</span></div>
                <div class='mb-1'><small class='text-muted'><i class='fas fa-map-marker-alt'></i> ${loc}</small></div>
                <p class='card-text mt-2'>${a.descricao || ''}</p>
                <div class='mb-2'>${beneficios}</div>
                <div class='mt-auto d-flex justify-content-between align-items-center'>
                    <strong class='text-primary fs-5'>R$ ${a.preco ? parseFloat(a.preco).toFixed(2) : (a.valor ? parseFloat(a.valor).toFixed(2) : '-')}</strong>
                    <div class='d-flex gap-2'>
                        <a class='btn btn-outline-success' href='${link}' target='_blank'>Contato</a>
                        <button class='btn btn-primary' data-bs-toggle='modal' data-id='${a.id}' data-bs-target='#modalOferta'>Ver Oferta</button>
                    </div>
                </div>
            </div>
        </div>
    </div>`;
}

function cardGuia(a){
    // Garante que o id e tipo estão corretos e únicos
    return `
    <div class='col-md-4 mb-4'>
        <div class='card h-100 shadow-sm'>
            <img src='${Array.isArray(a.imagens) && a.imagens.length > 0 ? a.imagens[0] : (a.imagem_principal ? a.imagem_principal : '/static/images/image.png')}' class='card-img-top' alt='${a.titulo || a.nome || 'Anúncio'}'>
            <div class='card-body d-flex flex-column'>
                <h5 class='card-title mb-1'>${a.titulo || a.nome || 'Anúncio'}</h5>
                <div class='mb-1 d-flex align-items-center'><small class='text-muted'>Publicado por: <b>${a.guia_nome || a.autor_nome || a.usuario_nome || a.nome_usuario || 'Usuário Anônimo'}</b></small></div>
                <div><span class='badge bg-info'>${a.tipo_evento || a.tipo || 'Guia'}</span>${a.data_evento ? ` <span class='badge bg-warning text-dark ms-2'>${a.data_evento}</span>` : ''}</div>
                <div class='mb-1'><small class='text-muted'><i class='fas fa-map-marker-alt'></i> ${a.localidade || a.local || a.cidade || ''}</small></div>
                <p class='card-text mt-2'>${a.descricao || ''}</p>
                <div class='mb-2'>${Array.isArray(a.beneficios) ? a.beneficios.map(window.chip).join('') : ''}</div>
                <div class='mt-auto d-flex justify-content-between align-items-center'>
                    <strong class='text-primary fs-5'>R$ ${a.preco ? parseFloat(a.preco).toFixed(2) : (a.valor ? parseFloat(a.valor).toFixed(2) : '-')}</strong>
                    <div class='d-flex gap-2'>
                        <button class='btn btn-primary' data-bs-toggle='modal' data-id='${a.id}' data-tipo='${a.tipo_evento || a.tipo || 'guia'}' data-bs-target='#modalOferta'>Ver Oferta</button>
                    </div>
                </div>
            </div>
        </div>
    </div>`;
}

function cardFrotista(a){
    return cardHospedagem(a);
}

// Função para inicializar o Swiper
function inicializarSwiperNoModal() {
    const modalElement = document.getElementById('modalOferta');
    if (!modalElement) {
        console.error('Modal #modalOferta não encontrado para inicializar Swiper!');
        return;
    }
    
    // Verificar se já existe um listener configurado
    const listeners = modalElement._swiperConfigured;
    if (listeners) {
        console.log('Swiper já configurado para este modal, pulando.');
        return;
    }
    
    // Marcar como configurado
    modalElement._swiperConfigured = true;
    
    // Configurar evento para inicializar o Swiper quando o modal for exibido
    modalElement.addEventListener('shown.bs.modal', function() {
        console.log('Modal exibido, inicializando Swiper');
        if (typeof Swiper !== 'undefined') {
            setTimeout(() => {
                try {
                    // Destruir Swiper anterior se existir
                    if (window.modalSwiper) {
                        console.log('Destruindo Swiper anterior');
                        window.modalSwiper.destroy();
                    }
                    
                    // Criar novo Swiper
                    window.modalSwiper = new Swiper('#swiperOferta', {
                        slidesPerView: 1,
                        spaceBetween: 30,
                        loop: true,
                        pagination: {
                            el: '.swiper-pagination',
                            clickable: true,
                        },
                        navigation: {
                            nextEl: '.swiper-button-next',
                            prevEl: '.swiper-button-prev',
                        },
                        autoplay: {
                            delay: 5000,
                        }
                    });
                    console.log('Swiper inicializado com sucesso');
                } catch (error) {
                    console.error('Erro ao inicializar Swiper:', error);
                }
            }, 300);
        } else {
            console.error('Swiper não está definido');
        }
    });
}

// Configurar inicialização do Swiper quando a página carregar
document.addEventListener('DOMContentLoaded', function() {
    console.log('Página carregada, configurando Swiper para modal');
    inicializarSwiperNoModal();
    
    // Também expor a função globalmente para caso o modal seja adicionado dinamicamente
    window.inicializarSwiperNoModal = inicializarSwiperNoModal;
});

// Exporte para uso global
window.cardHospedagem = cardHospedagem;
window.cardGuia = cardGuia;
window.cardFrotista = cardFrotista;
window.chip = chip;

// Função para exclusão de anúncio
document.addEventListener('click', function(e) {
    // Verifica se o clique foi no botão de exclusão (ícone de lixeira)
    if (e.target && (e.target.matches('.btn-excluir-anuncio') || e.target.closest('.btn-excluir-anuncio'))) {
        // Suporta clique no ícone dentro do botão
        const btn = e.target.closest('.btn-excluir-anuncio');
        const anuncioId = btn.getAttribute('data-id');
        if (!anuncioId) {
            alert('ID do anúncio não encontrado.');
            return;
        }
        if (!confirm('Tem certeza que deseja excluir este anúncio? Esta ação não pode ser desfeita.')) {
            return;
        }
        // Requisição DELETE para API
        fetch(`/api/v1/anuncios/${anuncioId}`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json'
            }
        })
        .then(response => {
            if (!response.ok) throw new Error('Erro ao excluir anúncio');
            // Remover linha da tabela
            const row = btn.closest('tr');
            if (row) row.remove();
            // Opcional: remover card se estiver em modo card
            const card = btn.closest('.card');
            if (card) card.remove();
            alert('Anúncio excluído com sucesso!');
        })
        .catch(error => {
            alert('Erro ao excluir anúncio.');
            console.error(error);
        });
    }
});
