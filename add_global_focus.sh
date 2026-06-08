cat << 'CSS' >> index.html

<style>
/* Added global focus styles for accessibility */
button:focus-visible,
[role="button"]:focus-visible,
.tab:focus-visible,
.sidebar-toggle:focus-visible,
.map-btn:focus-visible,
.street-view-btn:focus-visible,
.map-view-btn:focus-visible {
    outline: 2px solid var(--text-primary);
    outline-offset: 2px;
}

.place-card:focus-visible {
    outline: none !important; /* Retain custom box-shadow focus indicator */
}
</style>
CSS
