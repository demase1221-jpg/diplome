// =========================
// QR Echo Main JS
// =========================

console.log("QR Echo loaded");

// =========================
// Notifications
// =========================

function showNotification(message, type = "success") {

    const notification = document.createElement("div");

    notification.classList.add("notification");

    notification.innerText = message;

    if(type === "error"){
        notification.style.background = "#dc2626";
    }

    document.body.appendChild(notification);

    setTimeout(() => {
        notification.classList.add("show");
    }, 100);

    setTimeout(() => {

        notification.classList.remove("show");

        setTimeout(() => {
            notification.remove();
        }, 300);

    }, 3000);
}

// =========================
// Confirm Delete
// =========================

document.addEventListener("DOMContentLoaded", () => {

    const deleteButtons = document.querySelectorAll('a[href*="delete_qr"]');

    deleteButtons.forEach(button => {

        button.addEventListener("click", (e) => {

            const confirmDelete = confirm(
                "Вы уверены что хотите удалить QR-код?"
            );

            if(!confirmDelete){
                e.preventDefault();
            }

        });

    });

});

// =========================
// QR Form Validation
// =========================

document.addEventListener("DOMContentLoaded", () => {

    const qrForm = document.querySelector("form");

    if(qrForm){

        qrForm.addEventListener("submit", (e) => {

            const urlInput = document.querySelector(
                'input[name="url"]'
            );

            if(urlInput){

                const url = urlInput.value.trim();

                if(url.length < 5){

                    e.preventDefault();

                    showNotification(
                        "Введите корректную ссылку",
                        "error"
                    );

                    return;
                }

                if(
                    !url.startsWith("http://") &&
                    !url.startsWith("https://")
                ){

                    e.preventDefault();

                    showNotification(
                        "Ссылка должна начинаться с http:// или https://",
                        "error"
                    );

                    return;
                }

            }

        });

    }

});

// =========================
// Auto Hide Alerts
// =========================

document.addEventListener("DOMContentLoaded", () => {

    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(alert => {

        setTimeout(() => {

            alert.style.opacity = "0";

            setTimeout(() => {
                alert.remove();
            }, 500);

        }, 3000);

    });

});

// =========================
// QR Hover Animation
// =========================

document.addEventListener("DOMContentLoaded", () => {

    const qrCards = document.querySelectorAll(".qr-card");

    qrCards.forEach(card => {

        card.addEventListener("mouseenter", () => {

            card.style.transform = "translateY(-5px)";
            card.style.transition = "0.3s";

        });

        card.addEventListener("mouseleave", () => {

            card.style.transform = "translateY(0px)";

        });

    });

});

// =========================
// Copy QR Link
// =========================

function copyToClipboard(text){

    navigator.clipboard.writeText(text)
        .then(() => {

            showNotification("Ссылка скопирована");

        })
        .catch(() => {

            showNotification(
                "Ошибка копирования",
                "error"
            );

        });

}

// =========================
// Preview URL
// =========================

document.addEventListener("DOMContentLoaded", () => {

    const urlInput = document.querySelector(
        'input[name="url"]'
    );

    if(urlInput){

        const preview = document.createElement("p");

        preview.style.marginTop = "10px";
        preview.style.color = "#666";

        urlInput.parentNode.appendChild(preview);

        urlInput.addEventListener("input", () => {

            preview.innerText =
                "Будет создан QR для: " + urlInput.value;

        });

    }

});

// =========================
// Table Search
// =========================

document.addEventListener("DOMContentLoaded", () => {

    const searchInput = document.querySelector("#tableSearch");

    if(searchInput){

        searchInput.addEventListener("keyup", () => {

            const filter = searchInput.value.toLowerCase();

            const rows = document.querySelectorAll("table tr");

            rows.forEach((row, index) => {

                if(index === 0){
                    return;
                }

                const text = row.innerText.toLowerCase();

                if(text.includes(filter)){
                    row.style.display = "";
                }else{
                    row.style.display = "none";
                }

            });

        });

    }

});

// =========================
// Scroll To Top Button
// =========================

const scrollButton = document.createElement("button");

scrollButton.innerText = "↑";

scrollButton.id = "scrollTopBtn";

document.body.appendChild(scrollButton);

scrollButton.style.position = "fixed";
scrollButton.style.bottom = "20px";
scrollButton.style.right = "20px";
scrollButton.style.display = "none";
scrollButton.style.padding = "12px 15px";
scrollButton.style.borderRadius = "50%";
scrollButton.style.border = "none";
scrollButton.style.cursor = "pointer";
scrollButton.style.fontSize = "18px";

window.addEventListener("scroll", () => {

    if(window.scrollY > 300){
        scrollButton.style.display = "block";
    }else{
        scrollButton.style.display = "none";
    }

});

scrollButton.addEventListener("click", () => {

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });

});

// =========================
// Notifications CSS
// =========================

const style = document.createElement("style");

style.innerHTML = `
.notification{
    position: fixed;
    top: 20px;
    right: -400px;
    background: #16a34a;
    color: white;
    padding: 15px 25px;
    border-radius: 10px;
    transition: 0.3s;
    z-index: 9999;
    box-shadow: 0 5px 20px rgba(0,0,0,0.15);
}

.notification.show{
    right: 20px;
}
`;

document.head.appendChild(style);