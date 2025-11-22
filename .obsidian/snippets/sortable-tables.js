// Sortable Tables JavaScript for Obsidian
// Add this via Templater or Custom JS plugin

function makeTablesTortable() {
    const tables = document.querySelectorAll('.markdown-preview-view table');

    tables.forEach(table => {
        const headers = table.querySelectorAll('th');

        headers.forEach((header, columnIndex) => {
            // Skip if already has click handler
            if (header.classList.contains('sortable-header')) return;
            header.classList.add('sortable-header');

            header.addEventListener('click', () => {
                const tbody = table.querySelector('tbody');
                const rows = Array.from(tbody.querySelectorAll('tr'));

                // Determine sort direction
                const isAscending = header.classList.contains('sort-asc');

                // Remove sort classes from all headers
                headers.forEach(h => {
                    h.classList.remove('sort-asc', 'sort-desc');
                });

                // Add appropriate class
                if (isAscending) {
                    header.classList.add('sort-desc');
                } else {
                    header.classList.add('sort-asc');
                }

                // Sort rows
                rows.sort((a, b) => {
                    const aValue = a.cells[columnIndex].textContent.trim();
                    const bValue = b.cells[columnIndex].textContent.trim();

                    // Try to parse as number (handle $20B format)
                    const aNum = parseFloat(aValue.replace(/[$B,]/g, ''));
                    const bNum = parseFloat(bValue.replace(/[$B,]/g, ''));

                    if (!isNaN(aNum) && !isNaN(bNum)) {
                        // Numeric sort
                        return isAscending ? bNum - aNum : aNum - bNum;
                    } else {
                        // String sort
                        return isAscending
                            ? bValue.localeCompare(aValue)
                            : aValue.localeCompare(bValue);
                    }
                });

                // Reorder rows in DOM
                rows.forEach(row => tbody.appendChild(row));
            });
        });
    });
}

// Run on load and when switching files
if (typeof app !== 'undefined') {
    app.workspace.on('layout-change', makeTablesTortable);
    app.workspace.on('active-leaf-change', makeTablesTortable);
    setTimeout(makeTablesTortable, 1000);
}
