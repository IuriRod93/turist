// Alerta de reserva para dashboard do guia/agência
async function atualizarAlertaReservaGuia(){
    const el = document.getElementById('alertReservaStatus');
    if (!el) return;
    const id = localStorage.getItem('ultima_reserva_id');
    if (!id) { el.classList.add('d-none'); return; }
    try {
        const resp = await fetch('/api/v1/reservas/');
        if (!resp.ok) return;
        const arr = await resp.json();
        const res = Array.isArray(arr) ? arr.find(x => String(x.id) === String(id)) : null;
        if (!res){ el.classList.add('d-none'); return; }
        el.classList.remove('d-none');
        el.classList.toggle('alert-info', res.status === 'pendente');
        el.classList.toggle('alert-success', res.status === 'confirmada');
        el.classList.toggle('alert-danger', res.status === 'cancelada');
        el.innerHTML = `<strong>Reserva:</strong> ${res.codigo_reserva} — Status: <b>${res.status}</b>`;
    } catch {}
}
window.addEventListener('DOMContentLoaded', ()=>{
    atualizarAlertaReservaGuia();
    setInterval(atualizarAlertaReservaGuia, 20000);
});
