$(document).ready(function() {
    // Button elements
    const shuffleOnceButton = $("#shuffle_once_button");
    const continuousShuffleButton = $("#continuous_shuffle_button");
    const stopShuffleButton = $("#stop_shuffle_button");
    
    // Status elements
    const statusIndicator = $("#status_indicator");
    const modeIndicator = $("#mode_indicator");
    
    // Handle single shuffle button
    shuffleOnceButton.click(function() {
        // Disable buttons during operation
        setButtonsEnabled(false);
        
        $.ajax({
            url: "/shuffle_once",
            type: "post",
            success: function(response) {
                console.log(response);
                // Status will be updated by the status polling
                if (response.status === "error") {
                    alert(response.message);
                    // Re-enable buttons since operation didn't start
                    setButtonsEnabled(true, false);
                }
            },
            error: function() {
                alert("Error communicating with the shuffler");
                // Re-enable buttons on error
                setButtonsEnabled(true, false);
            }
        });
    });
    
    // Handle continuous shuffle button
    continuousShuffleButton.click(function() {
        // Disable buttons during operation
        setButtonsEnabled(false);
        
        $.ajax({
            url: "/start_continuous_shuffle",
            type: "post",
            success: function(response) {
                console.log(response);
                // Status will be updated by the status polling
                if (response.status === "error") {
                    alert(response.message);
                    // Re-enable buttons since operation didn't start
                    setButtonsEnabled(true, false);
                }
            },
            error: function() {
                alert("Error communicating with the shuffler");
                // Re-enable buttons on error
                setButtonsEnabled(true, false);
            }
        });
    });
    
    // Handle stop button
    stopShuffleButton.click(function() {
        $.ajax({
            url: "/stop_shuffle",
            type: "post",
            success: function(response) {
                console.log(response);
                // Status will be updated by the status polling
            },
            error: function() {
                alert("Error communicating with the shuffler");
            }
        });
    });
    
    // Function to enable/disable buttons based on machine state
    function setButtonsEnabled(isShuffling, isContinuous = false) {
        if (isShuffling) {
            // Machine is running - disable action buttons, enable stop button
            shuffleOnceButton.prop("disabled", true);
            continuousShuffleButton.prop("disabled", true);
            stopShuffleButton.prop("disabled", false);
        } else {
            // Machine is idle - enable action buttons, disable stop button
            shuffleOnceButton.prop("disabled", false);
            continuousShuffleButton.prop("disabled", false);
            stopShuffleButton.prop("disabled", true);
        }
    }
    
    // Update status display
    function updateStatusDisplay(isShuffling, isContinuous) {
        if (isShuffling) {
            statusIndicator.text("Machine Status: Running");
            statusIndicator.removeClass("text-success").addClass("text-danger");
            
            if (isContinuous) {
                modeIndicator.text("Mode: Continuous Shuffling");
            } else {
                modeIndicator.text("Mode: Single 52-Card Shuffle");
            }
        } else {
            statusIndicator.text("Machine Status: Idle");
            statusIndicator.removeClass("text-danger").addClass("text-success");
            modeIndicator.text("");
        }
    }
    
    // Poll for machine status
    function updateStatus() {
        $.ajax({
            url: "/get_status",
            type: "get",
            success: function(response) {
                // Update UI based on machine state
                setButtonsEnabled(
                    response.is_shuffling, 
                    response.continuous_mode
                );
                
                updateStatusDisplay(
                    response.is_shuffling, 
                    response.continuous_mode
                );
            }
        });
    }
    
    // Update status every 1 second
    setInterval(updateStatus, 1000);
    
    // Initial status update
    updateStatus();
});