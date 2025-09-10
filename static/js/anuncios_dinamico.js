// JS para alternar campos do formulário conforme o tipo de anúncio selecionado

document.addEventListener('DOMContentLoaded', function() {
    const tipoSelect = document.getElementById('tipoAnuncio');
    const camposDinamicos = document.getElementById('camposDinamicos');

    function renderCampos(tipo) {
        let html = '';
        if (tipo === 'hospedagem') {
            html = `
                <div class="row g-3">
                    <div class="col-md-4">
                        <label for="quarto" class="form-label">Nome do Quarto</label>
                        <input type="text" class="form-control" id="quarto" name="quarto" required>
                    </div>
                    <div class="col-md-4">
                        <label for="valor" class="form-label">Valor da Diária (R$)</label>
                        <input type="number" class="form-control" id="valor" name="valor" required min="0" step="0.01">
                    </div>
                    <div class="col-md-4">
                        <label for="localidade" class="form-label">Localidade</label>
                        <input type="text" class="form-control" id="localidade" name="localidade" required>
                    </div>
                </div>
                <div class="row g-3 mt-2">
                    <div class="col-md-6">
                        <label for="beneficios" class="form-label">Benefícios para o Cliente</label>
                        <input type="text" class="form-control" id="beneficios" name="beneficios" placeholder="Ex: Café da manhã, Wi-Fi, Piscina, etc." required>
                    </div>
                    <div class="col-md-6">
                        <label for="nota" class="form-label">Nota de Avaliação</label>
                        <select class="form-control" id="nota" name="nota" required>
                            <option value="">Selecione</option>
                            <option value="1">1</option>
                            <option value="2">2</option>
                            <option value="3">3</option>
                            <option value="4">4</option>
                            <option value="5">5</option>
                        </select>
                    </div>
                    <div class="col-md-6">
                        <label for="descricao" class="form-label">Descrição</label>
                        <input type="text" class="form-control" id="descricao" name="descricao" required>
                    </div>
                    <div class="col-md-6">
                        <label for="imagem_principal" class="form-label">Imagem Principal</label>
                        <input type="file" class="form-control" id="imagem_principal" name="imagem_principal" accept="image/*">
                    </div>
                </div>
                <div class="row g-3 mt-2">
                    <div class="col-md-12">
                        <label for="link_contato" class="form-label">WhatsApp para Contato</label>
                        <input type="text" class="form-control" id="link_contato" name="link_contato" required>
                    </div>
                </div>
            `;
        }
        if (camposDinamicos) {
            camposDinamicos.innerHTML = html;
        }
    }
                        <label for="detalhes" class="form-label">Detalhes Adicionais</label>
                        <textarea class="form-control" id="detalhes" name="detalhes" rows="2"></textarea>
                    </div>
                </div>
                <div class="row g-3 mt-2">
                    <div class="col-md-12">
                        <label for="link_contato" class="form-label">WhatsApp para Contato</label>
                        <input type="text" class="form-control" id="link_contato" name="link_contato" placeholder="Ex: 55999999999" required>
                    </div>
                </div>
            `;
        } else if (tipo === 'frotista') {
            html = `
                <div class="row g-3">
                    <div class="col-md-4">
                        <label for="veiculo" class="form-label">Tipo de Veículo</label>
                        <input type="text" class="form-control" id="veiculo" name="veiculo" required>
                    </div>
                    <div class="col-md-4">
                        <label for="valor" class="form-label">Valor do Serviço (R$)</label>
                        <input type="number" class="form-control" id="valor" name="valor" required min="0" step="0.01">
                    </div>
                    <div class="col-md-4">
                        <label for="localidade" class="form-label">Localidade</label>
                        <input type="text" class="form-control" id="localidade" name="localidade" required>
                    </div>
                </div>
                <div class="row g-3 mt-2">
                    <div class="col-md-6">
                        <label for="descricao" class="form-label">Descrição do Serviço</label>
                        <input type="text" class="form-control" id="descricao" name="descricao" required>
                    </div>
                    <div class="col-md-6">
                        <label for="imagem_principal" class="form-label">Imagem do Veículo</label>
                        <input type="file" class="form-control" id="imagem_principal" name="imagem_principal" accept="image/*">
                    </div>
                </div>
                <div class="row g-3 mt-2">
                    <div class="col-md-12">
                        <label for="link_contato" class="form-label">WhatsApp para Contato</label>
                        <input type="text" class="form-control" id="link_contato" name="link_contato" required>
                    </div>
                </div>
            `;
        } else if (tipo === 'guia') {
            html = `
                <div class="row g-3">
                    <div class="col-md-4">
                        <label for="local" class="form-label">Local do Evento/Viagem</label>
                        <input type="text" class="form-control" id="local" name="local" required>
                    </div>
                    <div class="col-md-4">
                        <label for="data_evento" class="form-label">Data do Evento</label>
                        <input type="date" class="form-control" id="data_evento" name="data_evento" required>
                    </div>
                    <div class="col-md-4">
                        <label for="link_contato" class="form-label">Link de Contato (WhatsApp/URL)</label>
                        <input type="text" class="form-control" id="link_contato" name="link_contato" required>
                    </div>
                </div>
                <div class="row g-3 mt-2">
                    <div class="col-md-4">
                        <label for="nota" class="form-label">Nota (0 a 10)</label>
                        <input type="number" class="form-control" id="nota" name="nota" min="0" max="10" required>
                    </div>
                    <div class="col-md-8">
                        <label for="descricao" class="form-label">Descrição</label>
                        <input type="text" class="form-control" id="descricao" name="descricao" required>
                    </div>
                </div>
                <div class="row g-3 mt-2">
                    <div class="col-md-12">
                        <label for="imagens" class="form-label">Fotos do Evento/Viagem</label>
                        <input type="file" class="form-control" id="imagens" name="imagens" multiple accept="image/*">
                    </div>
                </div>
                <div class="row g-3 mt-2">
                    <div class="col-md-12">
                        <label for="beneficios" class="form-label">Benefícios</label>
                        <input type="text" class="form-control" id="beneficios" name="beneficios" placeholder="Ex: Café da manhã, Wi-Fi, etc.">
                    </div>
                </div>
            `;
        } else if (tipo === 'passeio' || tipo === 'viagem') {
            html = `
                <div class="row g-3">
                    <div class="col-md-4">
                        <label for="local" class="form-label">Local do Passeio/Viagem</label>
                        <input type="text" class="form-control" id="local" name="local" required>
                    </div>
                    <div class="col-md-4">
                        <label for="data_evento" class="form-label">Data</label>
                        <input type="date" class="form-control" id="data_evento" name="data_evento" required>
                    </div>
                    <div class="col-md-4">
                        <label for="valor" class="form-label">Valor (R$)</label>
                        <input type="number" class="form-control" id="valor" name="valor" required min="0" step="0.01">
                    </div>
                </div>
                <div class="row g-3 mt-2">
                    <div class="col-md-6">
                        <label for="descricao" class="form-label">Descrição</label>
                        <input type="text" class="form-control" id="descricao" name="descricao" required>
                    </div>
                    <div class="col-md-6">
                        <label for="imagem_principal" class="form-label">Imagem Principal</label>
                        <input type="file" class="form-control" id="imagem_principal" name="imagem_principal" accept="image/*">
                    </div>
                </div>
                <div class="row g-3 mt-2">
                    <div class="col-md-12">
                        <label for="link_contato" class="form-label">WhatsApp para Contato</label>
                        <input type="text" class="form-control" id="link_contato" name="link_contato" required>
                    </div>
                </div>
            `;
        }
        if (camposDinamicos) {
            camposDinamicos.innerHTML = html;
        }
    }

    // Render inicial
    renderCampos(tipoSelect.value);
    tipoSelect.addEventListener('change', function() {
        renderCampos(this.value);
    });
});
