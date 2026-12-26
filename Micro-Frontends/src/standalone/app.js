class WeatherCard extends HTMLElement {
 connectedCallback(){this.innerHTML='<h2>Weather</h2><p>Temperature: 24 C</p><p>Humidity: 62%</p>';}
}
customElements.define('weather-card',WeatherCard);
class AlertsCard extends HTMLElement {
 connectedCallback(){this.innerHTML='<h2>Alerts</h2><p>No active alerts.</p><p>System running normally.</p>';}
}
customElements.define('alerts-card',AlertsCard);
class ProfileCard extends HTMLElement {
 connectedCallback(){this.innerHTML='<h2>Profile</h2><p>Student dashboard</p><p>Access: Standard</p>';}
}
customElements.define('profile-card',ProfileCard);
performance.mark('dashboard-ready');
