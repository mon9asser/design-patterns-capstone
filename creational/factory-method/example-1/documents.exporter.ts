interface DocumentExporter {
    export(content:string):string;
}

class CSVExporter implements DocumentExporter {
    public export(content:string): string {
        return `Exporting document as CSV: ${content}`;
    }
}

class PDFExporter implements DocumentExporter {
    public export(content:string): string {
        return `Exporting document as PDF: ${content}`;
    }
}

class ExcelExporter implements DocumentExporter {
    public export(content:string): string {
        return `Exporting document as Excel: ${content}`;
    }
}

class DocumentCreator {
    abstract createExporter(): DocumentExporter;

    exporter(content:string){
        
        const doc = this.createExporter();
        return doc.export(content);
        
    }
}


class CSV extends DocumentCreator {
    createExporter() {
        return new CSVExporter();
    }
}
class PDFE extends DocumentCreator {
    createExporter() {
        return new PDFExporter();
    }
}
class Excel extends DocumentCreator {
    createExporter() {
        return new ExcelExporter();
    }
}



const creators: DocumentCreator[] = [
    new CSV(),
    new PDFE(),
    new Excel()
];

const content = "Monthly Report";

for (const creator of creators) {
    const result = creator.exporter(content);
    console.log(result);
}