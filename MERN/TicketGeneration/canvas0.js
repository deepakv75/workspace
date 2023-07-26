const { createCanvas, loadImage } = require('canvas');
const QRCode = require('qrcode');
const fs = require('fs');

// Function to generate the QR code image
async function generateQRCode(text) {
  try {
    const canvas = createCanvas(200, 200); // Adjust size as needed
    await QRCode.toCanvas(canvas, text);
    const qrCodeDataURL = canvas.toDataURL();
    return qrCodeDataURL;
  } catch (error) {
    console.error('Error generating QR code:', error);
    return null;
  }
}

// Function to merge the QR code image with the ticket template
async function generateTicketWithQRCode(userData, templateImagePath, outputPath) {
  try {
    const qrCodeDataURL = await generateQRCode(userData.qrCodeText);

    // Load the ticket template image
    const template = await loadImage(templateImagePath);

    // Create a canvas to draw the ticket and QR code
    const canvas = createCanvas(template.width, template.height);
    const ctx = canvas.getContext('2d');

    // Draw the ticket template on the canvas
    ctx.drawImage(template, 0, 0, template.width, template.height);

    // Load the QR code image
    const qrCodeImage = await loadImage(qrCodeDataURL);

    // Position and draw the QR code on the ticket
    const qrCodeX = 100; // Adjust these coordinates to position the QR code as needed
    const qrCodeY = 200;
    const qrCodeWidth = 200; // Adjust the size of the QR code as needed
    const qrCodeHeight = 200;
    ctx.drawImage(qrCodeImage, qrCodeX, qrCodeY, qrCodeWidth, qrCodeHeight);

    // Save the merged ticket with QR code as a new image
    const out = fs.createWriteStream(outputPath);
    const stream = canvas.createPNGStream();
    stream.pipe(out);
    out.on('finish', () => {
      console.log('Ticket with QR code generated:', outputPath);
    });
  } catch (error) {
    console.error('Error generating ticket with QR code:', error);
  }
}

// Example usage:
const userData = {
  qrCodeText: 'https://example.com/tickets/123456', // Replace with your desired QR code data
  // Add other user data as needed for the ticket
};

const templateImagePath = './ticket_template.png'; // Replace with the path to your ticket template image
const outputPath = './output_ticket.png'; // Replace with the desired output file path

generateTicketWithQRCode(userData, templateImagePath, outputPath);
