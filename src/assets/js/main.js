var general = document.getElementById("app-general-button");
var io_button = document.getElementById("app-io-button");
var investments = document.getElementById("app-investment-button");

general.addEventListener("click", () => {
    let table = document.getElementsByClassName("data-table");
    
    let data_view = table[0].querySelector("tbody");
    
    data_view.innerHTML("<tr><td><span>Funcionando</span></td></tr>");

    // Em desenvolvimento
});
