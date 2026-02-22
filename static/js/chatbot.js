// function sendMessage() {
//     const input = document.getElementById("userInput");
//     const chatBox = document.getElementById("chatBox");

//     const message = input.value.trim();
//     if (!message) return;

//     // Show user message
//     chatBox.innerHTML += `
//         <div class="user-message">
//             <b>You:</b> ${message}
//         </div>
//     `;

//     input.value = "";
//     chatBox.scrollTop = chatBox.scrollHeight;


//     // Show typing indicator
// const typingIndicator = document.createElement("div");
// typingIndicator.className = "bot-message";
// typingIndicator.id = "typing-indicator";
// typingIndicator.innerHTML = "<i>Bot is typing...</i>";

// chatBox.appendChild(typingIndicator);
// chatBox.scrollTop = chatBox.scrollHeight;

//     // Send message to backend
//     fetch("/chatbot/message", {
//         method: "POST",
//         headers: {
//             "Content-Type": "application/json"
//         },
//         body: JSON.stringify({ message: message })
//     })
//     .then(response => {
//         if (!response.ok) {
//             throw new Error("Server response not OK");
//         }
//         return response.json();
//     })
//    .then(data => {
//     // Remove typing indicator
//     const typing = document.getElementById("typing-indicator");
//     if (typing) typing.remove();

//     const formattedReply = data.reply
//         .replace(/\n/g, "<br>")
//         .replace(/•/g, "&#8226;");

//     chatBox.innerHTML += `
//         <div class="bot-message">
//             <b>Bot:</b><br>${formattedReply}
//         </div>
//     `;

//         chatBox.scrollTop = chatBox.scrollHeight;
//     })

// //     .catch(error => {
// //         console.error("Chatbot Error:", error);
// //         chatBox.innerHTML += `
// //             <div class="bot-message error">
// //                 ⚠️ Chatbot server error. Please try again.
// //             </div>
// //         `;
// //         chatBox.scrollTop = chatBox.scrollHeight;
// //     });
// // }
// .catch(error => {
//     console.error("Chatbot Error:", error);

//     // Remove typing indicator if exists
//     const typing = document.getElementById("typing-indicator");
//     if (typing) typing.remove();

//     chatBox.innerHTML += `
//         <div class="bot-message error">
//             ⚠️ Chatbot server error. Please try again.
//         </div>
//     `;
// })
function sendMessage() {
    const input = document.getElementById("userInput");
    const chatBox = document.getElementById("chatBox");

    const message = input.value.trim();
    if (!message) return;

    /* ======================
       Show user message
    ====================== */
    chatBox.innerHTML += `
        <div class="user-message">
            <b>You:</b> ${message}
        </div>
    `;
    input.value = "";
    chatBox.scrollTop = chatBox.scrollHeight;

    /* ======================
       Show typing indicator
    ====================== */
    const typingIndicator = document.createElement("div");
    typingIndicator.className = "bot-message";
    typingIndicator.id = "typing-indicator";
    typingIndicator.innerHTML = "<i>Bot is typing...</i>";
    chatBox.appendChild(typingIndicator);
    chatBox.scrollTop = chatBox.scrollHeight;

    /* ======================
       Send message to backend
    ====================== */
    fetch("/chatbot/message", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Server response not OK");
        }
        return response.json();
    })
    .then(data => {
        /* Remove typing indicator */
        const typing = document.getElementById("typing-indicator");
        if (typing) typing.remove();

        /* Format bot reply */
        const formattedReply = data.reply
            .replace(/\n/g, "<br>")
            .replace(/•/g, "&#8226;");

        chatBox.innerHTML += `
            <div class="bot-message">
                <b>Bot:</b><br>${formattedReply}
            </div>
        `;
        chatBox.scrollTop = chatBox.scrollHeight;
    })
    .catch(error => {
        console.error("Chatbot Error:", error);

        /* Remove typing indicator if error occurs */
        const typing = document.getElementById("typing-indicator");
        if (typing) typing.remove();

        chatBox.innerHTML += `
            <div class="bot-message error">
                ⚠️ Chatbot server error. Please try again.
            </div>
        `;
        chatBox.scrollTop = chatBox.scrollHeight;
    });
}
