$(document).ready(function () {
  console.log("DOM is ready!");

  // Click handler for the convert button
  $("#check_btn").click(function (event) {
    event.preventDefault(); // Prevent default form submission
    console.log("button clicked");

    $.ajax({
      url: "/converter/",
      method: "POST",
      data: {
        num: $("#num").val(),
        csrfmiddlewaretoken: $("input[name=csrfmiddlewaretoken]").val()
      },
      success: function (response) {
        $("#num").val("");
        $("#num-error").text("");
        $("#result").text("Result: " + response.num + " °C → " + response.result + " °F");
      },
      error: function (error) {
        console.error("AJAX Error:", error);
        $("#result").text("An error occurred during conversion.");
      }
    });
  });
});
