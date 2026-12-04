/* Demo: open the parent gate on load so the dialog is visible without a tap. */
function openGate() { ux4gKids.gate({ onPass: function () { ux4gKids.toast("Welcome, grown-up!"); } }); }
document.getElementById("open").addEventListener("click", openGate);
openGate();
