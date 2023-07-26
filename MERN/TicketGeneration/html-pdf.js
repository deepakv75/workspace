const fs = require("fs");
const QRCode = require("qrcode");
const pdf = require("html-pdf");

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

// Function to create the custom ticket PDF
async function createCustomTicket(buyerData) {
  try {
    // Generate QR code image with buyer data
    const qrCodeImage = await generateQRCode(buyerData);

    // Create the custom ticket HTML template
    const ticketHTML = createTicketHTML(buyerData, qrCodeImage);

    // PDF generation options
    const pdfOptions = {
      format: "Letter",
      border: {
        top: "1cm",
        right: "1cm",
        bottom: "1cm",
        left: "1cm",
      },
    };

    // Generate PDF from the HTML template
    pdf.create(ticketHTML, pdfOptions).toFile("./custom_ticket.pdf", (err, res) => {
      if (err) {
        console.error("Error generating custom ticket PDF:", err);
      } else {
        console.log("Custom ticket PDF saved:", res.filename);
      }
    });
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
