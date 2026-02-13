// Este el código necesario para que el campo de búsqueda
// en los listados funcione correctamente al filtrar los elementos
// Necesita:
// -- Un div (y sólo uno) con class="lista-filtrada" compuesto por varios <a> o un div con class="list-item-complejo" que a su vez contiene los <a>
// -- Un input con id="filtro"

document.getElementById("filtro").addEventListener("keyup", function () {
    const texto = this.value.toLowerCase();
    
    const esItemComplejo = document.querySelectorAll(".lista-filtrada .list-item-complejo").length > 0;
    
    items = document.querySelectorAll(".lista-filtrada a");
    
    items.forEach(item => {
        const contenido = item.textContent.toLowerCase();
        const auxItem = esItemComplejo ? item.parentElement : item;        
        if (contenido.includes(texto)) {
            auxItem.classList.remove("d-none");
        } else {
            auxItem.classList.add("d-none");
        }
    });
});
