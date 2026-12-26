class WeatherCard extends HTMLElement {
 connectedCallback(){this.innerHTML='<h2>Weather</h2><p>Temperature: 24 C</p><p>Humidity: 62%</p>';}
}
customElements.define('weather-card',WeatherCard);
