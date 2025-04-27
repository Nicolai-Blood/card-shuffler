$(document).ready(function() {
    // Get the shuffle button
    const shuffleButton = $("#shuffle-button");

    // Handle shuffle button click
    shuffleButton.click(function() {
        console.log("Shuffle button clicked");

        // Disable the button during shuffling
        shuffleButton.prop("disabled", true);
        shuffleButton.text("Shuffling...");

        // Make AJAX request to start shuffling
        $.ajax({
            url: "/start_shuffle",
            type: "post",
            success: function(response) {
                console.log("Shuffle response:", response);

                // Start a timer to poll the server for shuffle status
                const checkInterval = setInterval(function() {
                    $.ajax({
                        url: "/get_shuffle_status",
                        type: "get",
                        success: function(statusResponse) {
                            if (!statusResponse.is_shuffling) {
                                // Shuffling is complete
                                clearInterval(checkInterval);
                                shuffleButton.prop("disabled", false);
                                shuffleButton.text("Shuffle");
                            }
                        }
                    });
                }, 1000);

                // Fallback timer in case polling fails
                setTimeout(function() {
                    clearInterval(checkInterval);
                    shuffleButton.prop("disabled", false);
                    shuffleButton.text("Shuffle");
                }, 10000); // Assume shuffling takes no more than 10 seconds
            },
            error: function(err) {
                console.error("Error communicating with the shuffler:", err);
                alert("Error communicating with the shuffler");
                shuffleButton.prop("disabled", false);
                shuffleButton.text("Shuffle");
            }
        });
    });

    // Add stop button functionality if needed
    const stopButton = $("#stop-shuffle-button");
    if (stopButton.length) {
        stopButton.click(function() {
            $.ajax({
                url: "/stop_shuffle",
                type: "post",
                success: function(response) {
                    console.log("Shuffle stopped:", response);
                    shuffleButton.prop("disabled", false);
                    shuffleButton.text("Shuffle");
                }
            });
        });
    }
});