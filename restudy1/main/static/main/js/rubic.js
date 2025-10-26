/*!
=========================================================
* Rubic Landing page
=========================================================

* Copyright: 2019 DevCRUD (https://devcrud.com)
* Licensed: (https://devcrud.com/licenses)
* Coded by www.devcrud.com

=========================================================

* The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
*/

// smooth scroll
$(document).ready(function(){
	$(".nav-link").on('click', function(event) {

    	if (this.hash !== "") {

			event.preventDefault();

			var hash = this.hash;

			$('html, body').animate({
				scrollTop: $(hash).offset().top
			}, 700, function(){
				window.location.hash = hash;
			});
      	} 
    });
});



    // Определите, зарегистрирован ли пользователь
    const isUserRegistered = false; // Замените на реальное условие проверки

    // Инициализация отображения интерфейса
    function initializeInterface() {
        if (isUserRegistered) {
            document.getElementById("registeredContent").style.display = "block";
            document.getElementById("unregisteredContent").style.display = "none";
        } else {
            document.getElementById("registeredContent").style.display = "none";
            document.getElementById("unregisteredContent").style.display = "block";
        }
    }

    // Показ и скрытие выпадающего меню
    function toggleDropdown() {
        const dropdown = document.getElementById("dropdownContent");
        dropdown.style.display = dropdown.style.display === "none" ? "block" : "none";
        hideForms();
    }

    // Скрытие форм для очистки интерфейса
    function hideForms() {
        document.getElementById("registerForm").style.display = "none";
        document.getElementById("loginForm").style.display = "none";
    }

    // Показ формы регистрации
    function showRegisterForm() {
        hideForms();
        document.getElementById("registerForm").style.display = "block";
    }

    // Показ формы авторизации
    function showLoginForm() {
        hideForms();
        document.getElementById("loginForm").style.display = "block";
    }

    // Заглушка для отправки заявки
    function submitApplication() {
        alert("Заявка отправлена!");
    }

    // Заглушка для регистрации
    function registerUser() {
        alert("Регистрация прошла успешно!");
    }

    // Заглушка для авторизации
    function loginUser() {
        alert("Авторизация прошла успешно!");
    }

    // Вызов инициализации интерфейса
    initializeInterface();

    document.addEventListener('DOMContentLoaded', function () {

    // Пример динамического отображения фотографий
    const fileInputs = document.querySelectorAll('input[type="file"]');
    fileInputs.forEach(input => {
        input.addEventListener('change', function (event) {
            const file = event.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function (e) {
                    const img = document.createElement('img');
                    img.src = e.target.result;
                    img.alt = "Uploaded Image";
                    img.classList.add('uploaded-photo');
                    document.querySelector('.photo-container').appendChild(img);
                };
                reader.readAsDataURL(file);
            }
        });
    });

    // Функция для динамического отображения нового фото
    document.querySelectorAll('.photo-container img').forEach(img => {
        img.style.objectFit = 'cover';  // Добавляем свойство object-fit
    });
});

    // edit_request_page.js

// Подтверждение удаления запроса
document.addEventListener('DOMContentLoaded', function() {
    const deleteRequestButton = document.querySelector("button[name='delete_request']");

    if (deleteRequestButton) {
        deleteRequestButton.addEventListener('click', function(event) {
            const confirmation = confirm("Вы уверены, что хотите удалить этот запрос?");
            if (!confirmation) {
                event.preventDefault(); // Отменить отправку формы, если пользователь отменил
            }
        });
    }
});

// Предварительный просмотр загружаемой фотографии
const photoInput = document.querySelector("input[name='photo']");
if (photoInput) {
    photoInput.addEventListener("change", function(event) {
        const file = event.target.files[0];
        if (file && file.type.startsWith("image/")) {
            const reader = new FileReader();
            reader.onload = function(e) {
                const previewImage = document.createElement("img");
                previewImage.src = e.target.result;
                previewImage.width = 200;
                previewImage.alt = "Предварительный просмотр";
                document.querySelector(".edit-request-page-content").appendChild(previewImage);
            };
            reader.readAsDataURL(file);
        }
    });
}
