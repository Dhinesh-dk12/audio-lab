const bitrateOptions = {
    ac3: generateBitrates(192, 1000, 64),
    eac3: generateBitrates(192, 2048, 64),
    flac: generateBitrates(192, 6000, 64),
    mp3: generateBitrates(128, 320, 64)
    };

function generateBitrates(min, max, step) {
    let list = [];
    for (let i = min; i <= max; i += step) {
        list.push(i);
        }
    return list;
    }

document.getElementById("fileFormat").addEventListener("change", function () {
    const selectedFormat = this.value;
    const bitrateDropdown = document.getElementById("fileBitrate");

        // Clear existing options
    bitrateDropdown.innerHTML = "";

    if (bitrateOptions[selectedFormat]) {
        bitrateOptions[selectedFormat].forEach(function (bitrate) {
            const option = document.createElement("option");
            option.value = bitrate;
            option.text = bitrate + " kbps";
            bitrateDropdown.appendChild(option);
            });
    } else {
        const option = document.createElement("option");
        option.text = "--Select Format First--";
        bitrateDropdown.appendChild(option);
        }
    });

const channelOptions = {
    mp3: ["Mono", "Stereo"],
    ac3: ["Stereo", "5.1"],
    eac3: ["Stereo", "5.1"],
    flac: ["Mono", "Stereo", "4.0", "4.1", "5.1"]
    };
function updateChannelOptions() {
    const format = document.getElementById("fileFormat").value;
    const audioChannel = document.getElementById("audioChannel");
    // Clear old options
    audioChannel.innerHTML = "";
        // Add new options based on selected format
    if (channelOptions[format]) {
        channelOptions[format].forEach(channel => {
        const option = document.createElement("option");
        option.value = channel;
        option.text = channel;
        audioChannel.appendChild(option);
        });
    }
}

