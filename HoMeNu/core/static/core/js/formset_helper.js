
// Este código añade funcionalidad a los botones que añaden y borran de forma dinámica los formsets.
// - Requisitos:
//  > Debe existir un botón con id="add-form"
//  > Debe exister un boton con id="remove-form"
//  > Los formsets deben estar dentro de un div con id='formset-container' y data-prefix="{{ formset.prefix }}"

document.addEventListener('DOMContentLoaded', function () {

    const addButton = document.getElementById('add-form');
    const removeButton = document.getElementById('remove-form');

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

        removeButton.classList.remove('d-none');
        removeButton.classList.add('d-flex', 'w-100', 'btn', 'btn-outline-danger', 'btn-lg', 'mb-3');

        ScrollFinal();

    });

    removeButton.addEventListener('click', function () {

        let formSets = formsetContainer.querySelectorAll(".formset-form");
        let totalFormSets = formSets.length

        if (totalFormSets > 0) {
            formSets[totalFormSets - 1].remove();
            totalFormSets -= 1;

            totalForms.value = 1 + totalFormSets;

            if (totalFormSets == 0) {
                removeButton.classList.add('d-none');
                removeButton.classList.remove('d-flex', 'w-100', 'btn', 'btn-outline-danger', 'btn-lg', 'mb-3');
            }
        }
    });

});
