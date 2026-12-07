const tabs = document.querySelectorAll(".tab");
const forms = document.querySelectorAll(".entry-form");

tabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    const selected = tab.dataset.form;
    tabs.forEach((item) => item.classList.toggle("active", item === tab));
    forms.forEach((form) => {
      form.classList.toggle("active", form.dataset.entry === selected);
    });
  });
});
