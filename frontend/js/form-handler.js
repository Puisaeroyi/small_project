// Initialize signature pads
let outgoingPad, incomingPad;

document.addEventListener('DOMContentLoaded', function() {
    initializeSignaturePads();
    setupFormSubmission();
});

function initializeSignaturePads() {
    const outgoingCanvas = document.getElementById('outgoing-signature-pad');
    const incomingCanvas = document.getElementById('incoming-signature-pad');

    // Set canvas size
    function resizeCanvas(canvas) {
        const ratio = Math.max(window.devicePixelRatio || 1, 1);
        canvas.width = canvas.offsetWidth * ratio;
        canvas.height = canvas.offsetHeight * ratio;
        canvas.getContext('2d').scale(ratio, ratio);
    }

    resizeCanvas(outgoingCanvas);
    resizeCanvas(incomingCanvas);

    outgoingPad = new SignaturePad(outgoingCanvas);
    incomingPad = new SignaturePad(incomingCanvas);
}

function clearSignature(type) {
    if (type === 'outgoing') {
        outgoingPad.clear();
    } else {
        incomingPad.clear();
    }
}

function setupFormSubmission() {
    const form = document.getElementById('handoverForm');
    form.addEventListener('submit', async function(e) {
        e.preventDefault();

        // Validate signatures
        if (outgoingPad.isEmpty() || incomingPad.isEmpty()) {
            showMessage('Please provide both signatures before generating PDF', 'error');
            return;
        }

        // Collect form data
        const formData = collectFormData();

        if (!formData) {
            showMessage('Please fill in all required fields', 'error');
            return;
        }

        // Show loading message
        showMessage('Generating PDF...', 'info');

        try {
            const response = await fetch('/api/generate-pdf', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });

            if (response.ok) {
                const blob = await response.blob();
                const timestamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, -5);
                const filename = `shift_handover_${timestamp}.pdf`;
                downloadBlob(blob, filename);
                showMessage('PDF generated successfully!', 'success');
            } else {
                const error = await response.json();
                showMessage(`Error: ${error.detail || 'Failed to generate PDF'}`, 'error');
            }
        } catch (error) {
            showMessage(`Error: ${error.message}`, 'error');
        }
    });
}

function collectFormData() {
    const form = document.getElementById('handoverForm');
    const formData = new FormData(form);

    // Build data object
    const data = {
        handover_datetime: formData.get('handover_datetime'),
        shift: formData.get('shift'),
        outgoing_operator: formData.get('outgoing_operator'),
        incoming_operator: formData.get('incoming_operator'),
        vms_status: formData.get('vms_status'),
        cameras_online: parseInt(formData.get('cameras_online')) || 0,
        cameras_offline: parseInt(formData.get('cameras_offline')) || 0,
        cameras_with_issues: formData.get('cameras_with_issues') || '',
        network_status: formData.get('network_status'),
        incidents: getIncidentsData(),
        client_directives: getDirectivesData(),
        scheduled_tasks: formData.get('scheduled_tasks') || '',
        reports_pending: formData.get('reports_pending') || '',
        other_tasks: formData.get('other_tasks') || '',
        special_events: formData.get('special_events') || '',
        safety_concerns: formData.get('safety_concerns') || '',
        outgoing_notes: formData.get('outgoing_notes') || '',
        incoming_notes: formData.get('incoming_notes') || '',
        outgoing_signature: outgoingPad.toDataURL(),
        incoming_signature: incomingPad.toDataURL()
    };

    return data;
}

function getIncidentsData() {
    const incidents = [];
    const container = document.getElementById('incidents-container');
    const incidentDivs = container.querySelectorAll('.incident-row');

    incidentDivs.forEach(div => {
        const id = div.querySelector('[name$="_id"]').value;
        const description = div.querySelector('[name$="_description"]').value;
        const priority = div.querySelector('[name$="_priority"]').value;
        const status = div.querySelector('[name$="_status"]').value;

        if (id || description || priority || status) {
            incidents.push({ id, description, priority, status });
        }
    });

    return incidents;
}

function getDirectivesData() {
    const directives = [];
    const container = document.getElementById('directives-container');
    const directiveDivs = container.querySelectorAll('.directive-row');

    directiveDivs.forEach(div => {
        const client = div.querySelector('[name$="_client"]').value;
        const request_details = div.querySelector('[name$="_request_details"]').value;
        const due_by = div.querySelector('[name$="_due_by"]').value;
        const status = div.querySelector('[name$="_status"]').value;

        if (client || request_details || due_by || status) {
            directives.push({ client, request_details, due_by, status });
        }
    });

    return directives;
}

let incidentCount = 0;
function addIncident() {
    const container = document.getElementById('incidents-container');
    const incidentDiv = document.createElement('div');
    incidentDiv.className = 'incident-row';
    incidentDiv.innerHTML = `
        <div class="table-row">
            <div class="form-group">
                <label>ID</label>
                <input type="text" name="incident_${incidentCount}_id" placeholder="INC-001">
            </div>
            <div class="form-group">
                <label>Description</label>
                <input type="text" name="incident_${incidentCount}_description" placeholder="Describe the incident">
            </div>
            <div class="form-group">
                <label>Priority</label>
                <select name="incident_${incidentCount}_priority">
                    <option value="Low">Low</option>
                    <option value="Medium">Medium</option>
                    <option value="High">High</option>
                    <option value="Critical">Critical</option>
                </select>
            </div>
            <div class="form-group">
                <label>Status</label>
                <select name="incident_${incidentCount}_status">
                    <option value="Open">Open</option>
                    <option value="In Progress">In Progress</option>
                    <option value="Resolved">Resolved</option>
                    <option value="Closed">Closed</option>
                </select>
            </div>
            <button type="button" class="btn-remove" onclick="removeIncident(this)">Remove</button>
        </div>
    `;
    container.appendChild(incidentDiv);
    incidentCount++;
}

function removeIncident(button) {
    button.closest('.incident-row').remove();
}

let directiveCount = 0;
function addDirective() {
    const container = document.getElementById('directives-container');
    const directiveDiv = document.createElement('div');
    directiveDiv.className = 'directive-row';
    directiveDiv.innerHTML = `
        <div class="table-row">
            <div class="form-group">
                <label>Client / Contact Person</label>
                <input type="text" name="directive_${directiveCount}_client" placeholder="Client name">
            </div>
            <div class="form-group">
                <label>Request / Directive Details</label>
                <input type="text" name="directive_${directiveCount}_request_details" placeholder="Details">
            </div>
            <div class="form-group">
                <label>Due By / Duration</label>
                <input type="text" name="directive_${directiveCount}_due_by" placeholder="Due date">
            </div>
            <div class="form-group">
                <label>Status</label>
                <select name="directive_${directiveCount}_status">
                    <option value="Pending">Pending</option>
                    <option value="In Progress">In Progress</option>
                    <option value="Completed">Completed</option>
                    <option value="On Hold">On Hold</option>
                </select>
            </div>
            <button type="button" class="btn-remove" onclick="removeDirective(this)">Remove</button>
        </div>
    `;
    container.appendChild(directiveDiv);
    directiveCount++;
}

function removeDirective(button) {
    button.closest('.directive-row').remove();
}

async function saveDraft() {
    // Validate basic required fields
    const formData = collectFormData();

    if (!formData) {
        showMessage('Please fill in basic information before saving draft', 'error');
        return;
    }

    showMessage('Saving draft...', 'info');

    try {
        const response = await fetch('/api/save-draft', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });

        if (response.ok) {
            const result = await response.json();
            showMessage(`Draft saved successfully! ID: ${result.draft_id}`, 'success');
        } else {
            const error = await response.json();
            showMessage(`Error: ${error.detail || 'Failed to save draft'}`, 'error');
        }
    } catch (error) {
        showMessage(`Error: ${error.message}`, 'error');
    }
}

function downloadBlob(blob, filename) {
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    window.URL.revokeObjectURL(url);
    document.body.removeChild(a);
}

function showMessage(message, type) {
    const messageDiv = document.getElementById('message');
    messageDiv.textContent = message;
    messageDiv.className = `message ${type}`;
    messageDiv.style.display = 'block';

    // Auto-hide after 5 seconds
    setTimeout(() => {
        messageDiv.style.display = 'none';
    }, 5000);
}
