// Notificações do cliente - dashboard
// Exibe notificações de reservas no sino do menu

document.addEventListener('DOMContentLoaded', function() {
    const bell = document.getElementById('notificationBell');
    const badge = document.getElementById('notificationBadge');
    const modal = document.getElementById('notificationModal');
    const modalBody = document.getElementById('notificationModalBody');
    if (!bell || !badge || !modal || !modalBody) return;

    async function carregarNotificacoes() {
        try {
            const resp = await fetch('/api/v1/notificacoes/');
            if (!resp.ok) throw new Error('Erro ao buscar notificações');
            const notificacoes = await resp.json();
            if (Array.isArray(notificacoes) && notificacoes.length > 0) {
                badge.textContent = notificacoes.length;
                badge.style.display = 'inline-block';
                modalBody.innerHTML = notificacoes.map(n => `
                    <div class="alert alert-info mb-2">
                        <b>${n.titulo || 'Nova reserva'}</b><br>
                        ${n.mensagem || ''}<br>
                        <small class="text-muted">${n.data || ''}</small>
                    </div>
                `).join('');
            } else {
                badge.style.display = 'none';
                modalBody.innerHTML = '<div class="text-center text-muted">Nenhuma notificação.</div>';
            }
        } catch {
            badge.style.display = 'none';
            modalBody.innerHTML = '<div class="alert alert-danger">Erro ao carregar notificações.</div>';
        }
    }

    bell.addEventListener('click', function() {
        carregarNotificacoes();
        const modalInstance = new bootstrap.Modal(modal);
        modalInstance.show();
    });

    // Carregar badge ao abrir página
    carregarNotificacoes();
});
