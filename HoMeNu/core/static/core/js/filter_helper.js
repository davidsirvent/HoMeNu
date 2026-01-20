// Este el código necesario para que el campo de búsqueda
// en los listados funcione correctamente al filtrar los elementos
// Necesita:
// -- Un div (y sólo uno) con class=".list-group" compuesto por varios <a>
// -- Un input con id="filtro"

document.getElementById("filtro").addEventListener("keyup", function () {
    const texto = this.value.toLowerCase();
    const items = document.querySelectorAll(".list-group a");

    items.forEach(item => {
      const contenido = item.textContent.toLowerCase();
      item.style.display = contenido.includes(texto) ? "" : "none";
    });
});
