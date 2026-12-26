class AlertsCard extends HTMLElement {
 connectedCallback(){this.innerHTML='<h2>Alerts</h2><p>No active alerts.</p><p>System running normally.</p>';}
}
customElements.define('alerts-card',AlertsCard);
