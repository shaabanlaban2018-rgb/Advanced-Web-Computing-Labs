class ProfileCard extends HTMLElement {
 connectedCallback(){this.innerHTML='<h2>Profile</h2><p>Student dashboard</p><p>Access: Standard</p>';}
}
customElements.define('profile-card',ProfileCard);
