const { createCanvas, loadImage } = require("canvas");
const QRCode = require("qrcode");
const fs = require("fs");

// Function to create the custom ticket
async function createCustomTicket(buyerData) {
  try {
    // Set up the canvas and context
    const canvas = createCanvas(400, 200);
    const ctx = canvas.getContext("2d");

    // Load the ticket template image (customize the path based on your template)
    const ticketTemplate = await loadImage("./ticket_template.png");
    ctx.drawImage(ticketTemplate, 0, 0, canvas.width, canvas.height);

    // Add buyer data to the ticket
    ctx.fillStyle = "black";
    ctx.font = "16px Arial";
    ctx.fillText(`Buyer Name: ${buyerData.name}`, 50, 50);
    ctx.fillText(`Ticket Number: ${buyerData.ticketNumber}`, 50, 80);
    ctx.fillText(`Departure Time: ${buyerData.departureTime}`, 50, 110);

    // Generate QR code with buyer data
    const qrCodeData = JSON.stringify(buyerData);
    const qrCodeOptions = { type: "image/jpeg", quality: 0.8, margin: 1 };
    const qrCodeImage = await QRCode.toDataURL(qrCodeData, qrCodeOptions);

    // Load the QR code image
    const qrCodeImageObj = await loadImage(qrCodeImage);

    // Draw the QR code onto the ticket
    const qrCodeX = 250;
    const qrCodeY = 50;
    const qrCodeWidth = 100;
    const qrCodeHeight = 100;
    ctx.drawImage(qrCodeImageObj, qrCodeX, qrCodeY, qrCodeWidth, qrCodeHeight);

    // Save the final ticket image
    const ticketImagePath = "./custom_ticket.png";
    const out = fs.createWriteStream(ticketImagePath);
    const stream = canvas.createPNGStream();
    stream.pipe(out);

    out.on("finish", () => {
      console.log("Custom ticket image saved:", ticketImagePath);
    });

    return ticketImagePath;
  } catch (error) {
    console.error("Error creating custom ticket:", error);
    return null;
  }
}

// Example usage:
const buyerData = {
  name: "John Doe",
  ticketNumber: "T12345",
  departureTime: "2023-07-28 10:00 AM",
};

createCustomTicket(buyerData);
