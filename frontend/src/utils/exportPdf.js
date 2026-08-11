import jsPDF from "jspdf";
import autoTable from "jspdf-autotable";

export function exportBlueprintAsPDF(result) {

    const doc = new jsPDF();

    doc.setFontSize(20);
    doc.text(
        "AI Software Engineering Blueprint",
        20,
        20
    );


    doc.setFontSize(14);
    doc.text(
        `Project: ${result.requirements.project_name}`,
        20,
        35
    );


    doc.save("Engineering_Blueprint.pdf");

}