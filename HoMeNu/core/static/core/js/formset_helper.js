
// Esta función añade de forma dinámica formsets.
// - Requisitos:
//  > Debe existir un botón con id="add-form"
//  > Los formsets deben estar dentro de un div con id='formset-container' y data-prefix="{{ formset.prefix }}"

document.addEventListener('DOMContentLoaded', function () {

    const addButton = document.getElementById('add-form');
    const formsetContainer = document.getElementById('formset-container');

    const prefix = formsetContainer.dataset.prefix;

    const totalForms = document.getElementById(`id_${prefix}-TOTAL_FORMS`);
    const emptyForm = document.getElementById('empty-form').innerHTML;

    addButton.addEventListener('click', function () {
        let formCount = parseInt(totalForms.value);

        let newForm = emptyForm.replace(/__prefix__/g, formCount);

        const div = document.createElement('div');
        div.classList.add('formset-form');
        div.innerHTML = newForm;

        formsetContainer.appendChild(div);

        totalForms.value = formCount + 1;
    });

});
