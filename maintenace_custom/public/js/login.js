frappe.ready(() => {
    if (window.location.pathname === "/login") {
        if (!document.querySelector("#custom-login-logo")) {
            const logo = document.createElement("img");
            logo.id = "custom-login-logo";
            logo.src = "/files/PMtech.jpeg"; // غيّر اسم الصورة حسب اللي رفعته
            logo.style.maxHeight = "120px";
            logo.style.margin = "30px auto";
            logo.style.display = "block";

            const wrapper = document.querySelector(".page-card");
            if (wrapper) {
                wrapper.prepend(logo);
            }
        }
    }
});
