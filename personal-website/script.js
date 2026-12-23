const themeButton = document.querySelector("#theme-toggle");
themeButton.addEventListener("click", () => {
  document.body.classList.toggle("dark");
});


document.querySelectorAll("section").forEach((section) => {
  const title = section.querySelector("h2");
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = title.textContent;
  button.setAttribute("aria-expanded", "true");
  title.textContent = "";
  title.appendChild(button);
  button.addEventListener("click", () => {
    const closed = section.classList.toggle("closed");
    button.setAttribute("aria-expanded", String(!closed));
  });
});


document.querySelectorAll("nav a").forEach((link) => {
  link.addEventListener("click", () => {
    const section = document.querySelector(link.getAttribute("href"));
    if (section.classList.contains("closed")) {
      section.querySelector("h2 button").click();
    }
  });
});