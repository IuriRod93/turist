// Exibe o modal de detalhes de anúncios
async function abrirModalDetalhesAnuncios(_, userId) {
    const modal = document.getElementById('modalDetalhesAnuncios');
    const detalhesDiv = document.getElementById('detalhes-anuncios-list');
    detalhesDiv.innerHTML = 'Carregando...';
    modal.style.display = 'block';
    try {
        // Busca todos usuários já carregados na tabela
        const usuariosResp = await fetch('/api/v1/admin/usuarios');
        if (!usuariosResp.ok) {
            detalhesDiv.innerHTML = '<p>Erro ao carregar anúncios.</p>';
            return;
        }
        const usuarios = await usuariosResp.json();
        const usuario = usuarios.find(u => u.id === userId);
        if (!usuario || !usuario.anuncios || usuario.anuncios.length === 0) {
            detalhesDiv.innerHTML = '<p>Nenhum anúncio cadastrado.</p>';
        } else {
            let html = `<div style="overflow-x:auto;"><table class="table modal-anuncios-table"><thead><tr><th>Imagem</th><th>Título</th><th>Tipo</th><th>Data</th><th>ID</th></tr></thead><tbody>`;
            usuario.anuncios.forEach(a => {
                let img = (a.imagens && a.imagens.length > 0) ? `<img src='${a.imagens[0]}' alt='img'>` : '';
                html += `<tr><td>${img}</td><td><b>${a.titulo}</b><br><small>${a.descricao || ''}</small></td><td>${a.tipo_evento || '-'}</td><td>${a.data_evento || '-'}</td><td>${a.id}</td></tr>`;
            });
            html += '</tbody></table></div>';
            detalhesDiv.innerHTML = html;
        }
    } catch (e) {
        detalhesDiv.innerHTML = '<p>Erro ao carregar anúncios.</p>';
    }
}
// Função utilitária para fechar modais por id
function fecharModal(modalId) {
    var modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'none';
    }
}
// Carregar usuários ao abrir a página
window.addEventListener('DOMContentLoaded', () => {
    carregarUsuarios();
});

async function excluirUsuario(id) {
    if (!confirm('Tem certeza que deseja excluir este usuário?')) return;
    const resp = await fetch(`/api/v1/admin/usuarios/${id}`, { method: 'DELETE' });
    if (resp.ok) {
        await carregarUsuarios();
    } else {
        alert('Erro ao excluir usuário!');
    }
}

// Bloquear/Desbloquear dinâmico
async function bloquearUsuario(id) {
    const resp = await fetch(`/api/v1/admin/usuarios/${id}/bloquear`, { method: 'POST' });
    if (resp.ok) await carregarUsuarios();
    else alert('Erro ao bloquear usuário!');
}
async function desbloquearUsuario(id) {
    const resp = await fetch(`/api/v1/admin/usuarios/${id}/desbloquear`, { method: 'POST' });
    if (resp.ok) await carregarUsuarios();
    else alert('Erro ao desbloquear usuário!');
}

// Função para mostrar/esconder campo plano
function mostrarPlanoUsuario() {
    var tipo = document.getElementById('tipo').value;
    var divPlano = document.getElementById('div_plano_usuario');
    if (tipo === 'empresa') {
        divPlano.style.display = '';
    } else {
        divPlano.style.display = 'none';
        document.getElementById('plano').value = '';
    }
}

// Atualizar chamada de editar para novo modal
function abrirModalEditarUsuario(usuarioJson) {
    const usuario = JSON.parse(decodeURIComponent(usuarioJson));
    // Preenche os campos do modal de edição
    document.getElementById('edit_user_id').value = usuario.id || '';
    document.getElementById('edit_nome').value = usuario.nome || '';
    document.getElementById('edit_email').value = usuario.email || '';
    document.getElementById('edit_username').value = usuario.username || '';
    document.getElementById('edit_tipo').value = usuario.tipo || '';
    document.getElementById('edit_plano').value = usuario.plano || '';
    document.getElementById('edit_dias_acesso').value = usuario.dias_acesso || '';
    mostrarPlanoEditarUsuario();
    document.getElementById('modalEditarUsuario').style.display = 'block';
}

function abrirModalResetarSenha(id) {
    document.getElementById('reset_id').value = id;
    document.getElementById('modalResetarSenha').style.display = 'block';
}
function fecharModalResetarSenha() {
    document.getElementById('modalResetarSenha').style.display = 'none';
}

async function criarUsuario() {
    const form = document.getElementById('formNovoUsuario');
    const formData = new FormData(form);
    const resp = await fetch('/api/v1/admin/usuarios', {
        method: 'POST',
        body: formData
    });
    if (resp.ok) {
        fecharModal('modalNovoUsuario');
        await carregarUsuarios();
    } else {
        alert('Erro ao criar usuário!');
    }
}

async function editarUsuario() {
    const id = document.getElementById('edit_user_id').value;
    const data = {
        nome: document.getElementById('edit_nome').value,
        email: document.getElementById('edit_email').value,
        username: document.getElementById('edit_username').value,
        tipo: document.getElementById('edit_tipo').value,
        plano: document.getElementById('edit_plano').value,
        dias_acesso: document.getElementById('edit_dias_acesso').value
    };
    const resp = await fetch(`/api/v1/admin/usuarios/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
    });
    if (resp.ok) location.reload();
    else alert('Erro ao editar usuário!');
}

async function bloquearUsuario(id) {
    const resp = await fetch(`/api/v1/admin/usuarios/${id}/bloquear`, { method: 'POST' });
    if (resp.ok) location.reload();
    else alert('Erro ao bloquear usuário!');
}

async function desbloquearUsuario(id) {
    const resp = await fetch(`/api/v1/admin/usuarios/${id}/desbloquear`, { method: 'POST' });
    if (resp.ok) location.reload();
    else alert('Erro ao desbloquear usuário!');
}

async function carregarUsuarios() {
    const tbody = document.getElementById('usuarios-tbody');
    tbody.innerHTML = '<tr><td colspan="8">Carregando...</td></tr>';
    try {
        const resp = await fetch('/api/v1/admin/usuarios');
        if (!resp.ok) {
            tbody.innerHTML = `<tr><td colspan="8">Erro ao carregar usuários.</td></tr>`;
            return;
        }
        const usuarios = await resp.json();
        tbody.innerHTML = '';
        usuarios.forEach(u => {
            let status = u.ativo ? 'Ativo' : 'Bloqueado';
            let plano = u.plano || '-';
            let tipo = (u.user_type && u.user_type !== 'undefined') ? u.user_type : (u.tipo && u.tipo !== 'undefined' ? u.tipo : '-');
            let tipoLabel = '-';
            if (tipo === 'cliente') tipoLabel = 'Cliente';
            else if (tipo === 'empresa') tipoLabel = 'Empresa';
            else if (tipo === 'admin') tipoLabel = 'Admin';
            else if (tipo === 'hospede') tipoLabel = 'Hóspede';
            else if (tipo === 'guia') tipoLabel = 'Guia';
            else if (tipo === 'agencia') tipoLabel = 'Agência';
            else if (tipo === 'frotista') tipoLabel = 'Frotista';
            let username = (u.username && u.username !== 'undefined') ? u.username : '-';
            let nome = (u.full_name && u.full_name !== 'undefined') ? u.full_name : (u.nome && u.nome !== 'undefined' ? u.nome : username);
            let anunciosArr = Array.isArray(u.anuncios) ? u.anuncios : [];
            tbody.innerHTML += `
                <tr>
                    <td>${u.id}</td>
                    <td>${nome}</td>
                    <td>${u.email}</td>
                    <td>${tipoLabel}</td>
                    <td>${plano}</td>
                    <td>${u.dias_acesso || '-'}</td>
                    <td>${status}</td>
                    <td style="min-width:170px;">
                            <button onclick="abrirModalDetalhesAnuncios(null, ${u.id})" class="btn btn-sm btn-secondary">Ver Anúncios (${anunciosArr.length})</button>
                            <button onclick="abrirModalEditarUsuario('${encodeURIComponent(JSON.stringify({id: u.id, nome: nome, email: u.email, username: username, tipo: tipo, plano: u.plano || '', dias_acesso: u.dias_acesso || '', ativo: u.ativo}))}')" class="btn btn-sm btn-info">Editar</button>
                            <button onclick="${u.ativo ? 'bloquearUsuario' : 'desbloquearUsuario'}('${u.id}')" class="btn btn-sm btn-warning">${u.ativo ? 'Bloquear' : 'Desbloquear'}</button>
                            <button onclick="abrirModalResetarSenha('${u.id}')" class="btn btn-sm btn-danger">Resetar Senha</button>
                            <button onclick="excluirUsuario('${u.id}')" class="btn btn-sm btn-outline-danger">Excluir</button>
                    </td>
                </tr>
            `;
        });
        if (usuarios.length === 0) {
            tbody.innerHTML = '<tr><td colspan="8">Nenhum usuário encontrado.</td></tr>';
        }
    } catch (e) {
        tbody.innerHTML = `<tr><td colspan="8">Erro ao carregar usuários.</td></tr>`;
    }
}
