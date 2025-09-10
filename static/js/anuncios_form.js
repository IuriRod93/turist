// JS para envio dinâmico do formulário de anúncio centralizado

document.addEventListener('DOMContentLoaded', function() {
    const formNovoAnuncio = document.getElementById('formNovoAnuncio');
    // Garante que o envio será disparado ao clicar no botão
    const btnCriarAnuncio = document.getElementById('btnCriarAnuncio');
    if (btnCriarAnuncio && formNovoAnuncio) {
        btnCriarAnuncio.addEventListener('click', function() {
            formNovoAnuncio.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true }));
        });
    }
    if (!formNovoAnuncio) return;
    formNovoAnuncio.addEventListener('submit', async function(e) {
        e.preventDefault();
        // Monta os dados conforme esperado pelo backend
        const formData = new FormData();
        formData.append('titulo', document.getElementById('titulo').value.trim());
        // Adiciona todos os tipos selecionados corretamente (igual frotista)
        const tiposMulti = document.getElementById('tipos');
        if (tiposMulti) {
            formData.delete('tipos');
            Array.from(tiposMulti.selectedOptions).forEach(opt => {
                formData.append('tipos', opt.value);
            });
        }
        // Benefícios como múltiplos campos
        const beneficios = document.getElementById('beneficios');
        if (beneficios) {
            const arr = beneficios.value.split(',').map(b => b.trim()).filter(Boolean);
            formData.delete('beneficios');
            arr.forEach(b => formData.append('beneficios', b));
        }
        // Imagem principal
        const imgPrincipal = document.getElementById('imagem_principal');
        if (imgPrincipal && imgPrincipal.files[0]) {
            formData.set('imagem_principal', imgPrincipal.files[0]);
        }
        // Imagens adicionais
        const imgs = document.getElementById('imagens');
        if (imgs) {
            for (let i = 0; i < imgs.files.length; i++) {
                formData.append('imagens', imgs.files[i]);
            }
        }
        // Adiciona o ID do usuário logado se existir
        const userIdInput = document.getElementById('userId');
        if (userIdInput && userIdInput.value) {
            formData.append('user_id', userIdInput.value);
        }
        formData.append('descricao', document.querySelector('textarea[name="descricao"]').value.trim());
        // Detecta se é hospedagem
        let tiposSelecionados = [];
        if (tiposMulti) {
            tiposSelecionados = Array.from(tiposMulti.selectedOptions).map(opt => opt.value);
        }
        if (tiposSelecionados.includes('hospedagem')) {
            formData.append('localidade', document.getElementById('local').value.trim());
            let valor = document.getElementById('preco').value.trim();
            valor = valor.replace(',', '.');
            formData.append('valor', valor);
        } else {
            formData.append('local', document.getElementById('local').value.trim());
            let preco = document.getElementById('preco').value.trim();
            preco = preco.replace(',', '.');
            formData.append('preco', preco);
        }
        // Link do WhatsApp
        formData.append('link_contato', 'https://wa.me/' + document.getElementById('link_contato').value.replace(/\D/g, ''));
        try {
            const resp = await fetch('/api/v1/anuncios/', {
                method: 'POST',
                body: formData
            });
            if (resp.ok) {
                formNovoAnuncio.reset();
                document.getElementById('mensagemAnuncio').innerHTML = '<div class="alert alert-success">Anúncio criado!</div>';
                window.parent.postMessage({ action: "atualizarDashboardCliente" }, "*");
            } else {
                let erro = 'Erro ao criar anúncio.';
                try { erro = (await resp.json()).detail || erro; } catch {}
                document.getElementById('mensagemAnuncio').innerHTML = `<div class="alert alert-danger">${erro}</div>`;
            }
        } catch {
            document.getElementById('mensagemAnuncio').innerHTML = '<div class="alert alert-danger">Erro ao criar anúncio.</div>';
        }
    });
});
