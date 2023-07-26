const fs = require("fs");
const QRCode = require("qrcode");
const puppeteer = require("puppeteer");

// Function to generate QR code with buyer data
async function generateQRCode(buyerData) {
  try {
    const qrCodeData = JSON.stringify(buyerData);
    const qrCodeOptions = { type: "image/jpeg", quality: 0.8, margin: 1 };
    const qrCodeImage = await QRCode.toDataURL(qrCodeData, qrCodeOptions);
    return qrCodeImage;
  } catch (error) {
    console.error("Error generating QR code:", error);
    return null;
  }
}

// Function to create the custom ticket HTML template
function createTicketHTML(buyerData, qrCodeImage) {
  return `
    <div style="text-align: center;">
      <h2>Custom Ticket</h2>
      <p>Buyer Name: ${buyerData.name}</p>
      <p>Ticket Number: ${buyerData.ticketNumber}</p>
      <p>Departure Time: ${buyerData.departureTime}</p>
      <img src="${qrCodeImage}" alt="QR Code" />
    </div>
  `;
}

// Function to create the custom ticket image
async function createCustomTicket(buyerData) {
  try {
    // Generate QR code image with buyer data
    const qrCodeImage = await generateQRCode(buyerData);

    // Create the custom ticket HTML template
    const ticketHTML = createTicketHTML(buyerData, qrCodeImage);

    // Launch a headless browser using puppeteer
    const browser = await puppeteer.launch();
    const page = await browser.newPage();

    // Set the content of the page to the ticket HTML template
    await page.setContent(ticketHTML);

    // Wait for any additional content to load (if needed)
    await page.waitForTimeout(1000);

    // Screenshot the page (the ticket) as an image
    const ticketImageBuffer = await page.screenshot();

    // Close the browser
    await browser.close();

    // Save the final ticket image
    const ticketImagePath = "./custom_ticket.png";
    fs.writeFileSync(ticketImagePath, ticketImageBuffer);

    console.log("Custom ticket image saved:", ticketImagePath);
  } catch (error) {
    console.error("Error creating custom ticket:", error);
  }
}

// Example usage:
const buyerData = {
  name: "John Doe",
  ticketNumber: "T12345",
  departureTime: "2023-07-28 10:00 AM",
};

createCustomTicket(buyerData);
