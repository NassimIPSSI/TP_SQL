const API_URL = "/api/cars";

let cars = [];

const table = document.getElementById("cars-table");
const dialog = document.getElementById("car-dialog");
const form = document.getElementById("car-form");
const search = document.getElementById("search");

const formError = document.getElementById("form-error");
const submitButton = form.querySelector('button[type="submit"]');

document.getElementById("year").max =
    new Date().getFullYear() + 1;

async function request(path = "", options = {}) {
    const response = await fetch(API_URL + path, options);

    if (!response.ok) {
        const error = await response.json().catch(() => ({}));

        const detail = Array.isArray(error.detail)
            ? error.detail.map(item => item.msg).join(" ; ")
            : error.detail;

        throw new Error(
            detail || `Erreur HTTP ${response.status}`
        );
    }

    if (response.status === 204) {
        return null;
    }

    return response.json();
}


async function loadCars() {
    try {
        cars = await request();

        renderCars();
        updateStats();

    } catch (error) {
        showMessage(error.message, true);
    }
}


async function createCar(data) {
    return request("", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });
}


async function getCar(id) {
    return request(`/${id}`);
}


async function updateCar(id, data) {
    return request(`/${id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });
}


async function deleteCar(id) {
    return request(`/${id}`, {
        method: "DELETE"
    });
}

function formatPrice(price) {
    return Number(price).toLocaleString("fr-FR", {
        style: "currency",
        currency: "EUR"
    });
}


function addCell(row, value) {
    const cell = document.createElement("td");
    cell.textContent = value;
    row.appendChild(cell);
}


function renderCars() {
    table.replaceChildren();

    const query = search.value.toLowerCase().trim();

    const filteredCars = cars.filter(car =>
        `${car.brand} ${car.model} ${car.color} ${car.year}`
            .toLowerCase()
            .includes(query)
    );

    if (filteredCars.length === 0) {
        const row = table.insertRow();
        const cell = row.insertCell();

        cell.colSpan = 7;
        cell.className = "empty";
        cell.textContent = "Aucun véhicule trouvé.";

        return;
    }

    filteredCars.forEach(car => {
        const row = document.createElement("tr");

        addCell(row, car.brand);
        addCell(row, car.model);
        addCell(row, car.year);
        addCell(row, car.color);
        addCell(row, formatPrice(car.price));

        addCell(
            row,
            Number(car.mileage).toLocaleString("fr-FR") + " km"
        );

        const actions = document.createElement("td");

        const editButton = document.createElement("button");
        editButton.textContent = "Modifier";
        editButton.className = "edit";

        editButton.addEventListener("click", () => {
            openEditForm(car.id);
        });

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Supprimer";
        deleteButton.className = "delete";

        deleteButton.addEventListener("click", () => {
            confirmDelete(car.id);
        });

        actions.append(editButton, deleteButton);
        row.appendChild(actions);

        table.appendChild(row);
    });
}


function updateStats() {
    document.getElementById("car-count").textContent =
        cars.length;

    const total = cars.reduce(
        (sum, car) => sum + Number(car.price),
        0
    );

    document.getElementById("total-value").textContent =
        formatPrice(total);
}


function openCreateForm() {
    form.reset();

    formError.textContent = "";

    document.getElementById("car-id").value = "";
    document.getElementById("form-title").textContent =
        "Ajouter une voiture";

    dialog.showModal();
}

async function openEditForm(id) {
    try {
        const car = await getCar(id);

        form.reset();
        formError.textContent = "";

        document.getElementById("form-title").textContent =
            "Modifier une voiture";

        document.getElementById("car-id").value = car.id;
        document.getElementById("brand").value = car.brand;
        document.getElementById("model").value = car.model;
        document.getElementById("year").value = car.year;
        document.getElementById("color").value = car.color;
        document.getElementById("price").value = car.price;
        document.getElementById("mileage").value = car.mileage;

        dialog.showModal();

    } catch (error) {
        showMessage(error.message, true);
    }
}

function getFormData() {
    return {
        brand: document.getElementById("brand").value.trim(),
        model: document.getElementById("model").value.trim(),
        year: Number(document.getElementById("year").value),
        color: document.getElementById("color").value.trim(),
        price: document.getElementById("price").value,
        mileage: Number(document.getElementById("mileage").value)
    };
}

async function handleSubmit(event) {
    event.preventDefault();

    const id = document.getElementById("car-id").value;
    const data = getFormData();

    formError.textContent = "";
    submitButton.disabled = true;

    try {
        if (id) {
            await updateCar(id, data);
            showMessage("Voiture modifiée avec succès.");
        } else {
            await createCar(data);
            showMessage("Voiture ajoutée avec succès.");
        }

        dialog.close();

        await loadCars();

    } catch (error) {
        formError.textContent = error.message;

    } finally {
        submitButton.disabled = false;
    }
}

async function confirmDelete(id) {
    const car = cars.find(car => car.id === id);

    if (!car) {
        return;
    }

    const confirmed = confirm(
        `Supprimer ${car.brand} ${car.model} ?`
    );

    if (!confirmed) {
        return;
    }

    try {
        await deleteCar(id);

        showMessage("Voiture supprimée avec succès.");

        await loadCars();

    } catch (error) {
        showMessage(error.message, true);
    }
}

function showMessage(message, isError = false) {
    const element = document.getElementById("message");

    element.textContent = message;
    element.className = isError ? "error" : "";
}

document.getElementById("add-button")
    .addEventListener("click", openCreateForm);

document.getElementById("cancel-button")
    .addEventListener("click", () => dialog.close());

form.addEventListener("submit", handleSubmit);

search.addEventListener("input", renderCars);

loadCars();