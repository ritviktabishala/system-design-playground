let selectedArchitectureId = null;
let currentComponents = [];
let componentMap = {};

let selectedArchitectureElement = null;

const templates = {

    url_shortener: {

        components: [
            ["LB", "load_balancer"],
            ["API", "api_server"],
            ["Cache", "cache"],
            ["Database", "database"]
        ],

        connections: [
            [0,1],
            [1,2],
            [1,3]
        ]
    },

    chat_app: {

        components: [
            ["LB", "load_balancer"],
            ["Chat API", "api_server"],
            ["Message Queue", "message_queue"],
            ["Database", "database"]
        ],

        connections: [
            [0,1],
            [1,2],
            [2,3]
        ]
    },

    ecommerce: {

        components: [
            ["LB", "load_balancer"],
            ["Product API", "api_server"],
            ["Cache", "cache"],
            ["Database", "database"],
            ["Storage", "storage"]
        ],

        connections: [
            [0,1],
            [1,2],
            [1,3],
            [1,4]
        ]
    }
};

async function loadArchitectures() {
    const architectures = await getArchitectures();

    const list = document.getElementById("architecture-list");
    list.innerHTML = "";

    for (const architecture of architectures) {
        const li = document.createElement("li");
        li.textContent = architecture.name;
        li.addEventListener("click", async () => {

            if (selectedArchitectureElement) {
                selectedArchitectureElement.classList.remove("selected");
            }
        
            selectedArchitectureElement = li;
            li.classList.add("selected");
            
            selectedArchitectureId = architecture.id;
        
            document.getElementById(
                "selected-architecture-name"
            ).textContent = architecture.name;
        
            await loadComponents(architecture.id);
            await loadConnections(architecture.id);
            await loadSummary(architecture.id);
            await loadGraph(architecture.id);

            const findings = document.getElementById("analysis-list");
            findings.innerHTML = "<li>Run analysis to see findings.</li>";
        });
        list.appendChild(li);
    }
}

async function loadComponents(architectureId) {
    const components = await getComponents(architectureId);

    currentComponents = components;
    componentMap = {};

    for (const component of components) {
        componentMap[component.id] = component;
    }

    const source = document.getElementById("source-component");
    const target = document.getElementById("target-component");
    
    source.innerHTML = "";
    target.innerHTML = "";
    
    for (const component of components) {
        source.innerHTML += `
            <option value="${component.id}">
                ${component.name}
            </option>
        `;
    
        target.innerHTML += `
            <option value="${component.id}">
                ${component.name}
            </option>
        `;
    }

    const list = document.getElementById("component-list");
    list.innerHTML = "";

    for (const component of components) {
        const li = document.createElement("li");

        li.textContent =
            `${component.name} (${component.component_type})`;

            const deleteBtn = document.createElement("button");
            deleteBtn.textContent = "❌";
        
            deleteBtn.onclick = async () => {
                await deleteComponent(component.id);
                await loadComponents(selectedArchitectureId);
                await loadSummary(selectedArchitectureId);
            };
        
            li.appendChild(deleteBtn);

        list.appendChild(li);
    }
}

loadArchitectures();

const createButton = document.getElementById(
    "create-architecture-btn"
);

createButton.addEventListener("click", async () => {

    const name =
        document.getElementById(
            "architecture-name"
        ).value;

    if (!name) {
        alert("Enter architecture name");
        return;
    }

    const templateName =
        document.getElementById(
            "architecture-template"
        ).value;

    const architecture =
        await createArchitecture(
            name,
            ""
        );

    if (templateName === "") {

        document.getElementById(
            "architecture-name"
        ).value = "";

        await loadArchitectures();
        return;
    }

    const template =
        templates[templateName];

    const componentIds = [];

    for (
        const [componentName, componentType]
        of template.components
    ) {

        const component =
            await createComponent(
                architecture.id,
                componentName,
                componentType
            );

        componentIds.push(
            component.id
        );
    }

    for (
        const [sourceIndex, targetIndex]
        of template.connections
    ) {

        await createConnection(
            architecture.id,
            componentIds[sourceIndex],
            componentIds[targetIndex]
        );
    }

    document.getElementById(
        "architecture-name"
    ).value = "";

    document.getElementById(
        "architecture-template"
    ).value = "";

    await loadArchitectures();
});

const addComponentButton = document.getElementById(
    "add-component-btn"
);

addComponentButton.addEventListener("click", async () => {

    if (selectedArchitectureId === null) {
        alert("Please select an architecture first.");
        return;
    }

    const name = document.getElementById("component-name").value;
    const type = document.getElementById("component-type").value;
    
    if (!name) {
        alert("Enter a component name.");
        return;
    }
    
    await createComponent(
        selectedArchitectureId,
        name,
        type
    );
    
    document.getElementById("component-name").value = "";
    
    await loadComponents(selectedArchitectureId);
    await loadGraph(selectedArchitectureId);
    await loadSummary(selectedArchitectureId);
    const findings = document.getElementById("analysis-list");
    findings.innerHTML = "<li>Run analysis to see findings.</li>";
});

async function loadConnections(architectureId) {
    const connections = await getConnections(architectureId);

    const list = document.getElementById("connection-list");
    list.innerHTML = "";

    for (const connection of connections) {

        const li = document.createElement("li");

        const source =
            componentMap[
                connection.source_component_id
            ];

        const target =
            componentMap[
                connection.target_component_id
            ];

        li.textContent =
            `${source.name} → ${target.name} `;

        const deleteBtn = document.createElement("button");
        deleteBtn.textContent = "❌";

        deleteBtn.onclick = async () => {
            await deleteConnection(connection.id);
            await loadConnections(selectedArchitectureId);
            await loadSummary(selectedArchitectureId);
        };

        li.appendChild(deleteBtn);
        list.appendChild(li);
    }
}

async function loadAnalysis(architectureId) {
    const analysis = await getAnalysis(architectureId);

    const list = document.getElementById("analysis-list");
    list.innerHTML = "";

    for (const finding of analysis.findings) {
        const li = document.createElement("li");
        
        li.classList.add("analysis-list", `severity-${finding.severity}`);
        
        li.textContent = `[${finding.severity.toUpperCase()}] ${finding.message}`;
    
        list.appendChild(li);
    }
}

const analysisButton = document.getElementById(
    "run-analysis-btn"
);

analysisButton.addEventListener("click", async () => {

    if (selectedArchitectureId === null) {
        alert("Please select an architecture first.");
        return;
    }

    await loadAnalysis(selectedArchitectureId);
});

async function loadSummary(architectureId) {
    const summary = await getSummary(architectureId);

    const summaryContainer = document.getElementById("summary-list");
    summaryContainer.innerHTML = "";

    const metrics = [
        { name: "Total Components", value: summary.total_components },
        { name: "Total Connections", value: summary.total_connections },
        { name: "Load Balancers", value: summary.load_balancers },
        { name: "API Servers", value: summary.api_servers },
        { name: "Databases", value: summary.databases },
        { name: "Caches", value: summary.caches },
        { name: "Message Queues", value: summary.message_queues },
        { name: "CDNs", value: summary.cdns },
        { name: "Storages", value: summary.storages }
    ];

    for (const metric of metrics) {
        const card = document.createElement("div");
        card.classList.add("summary-card");
        
        card.innerHTML = `
            <div style="font-size: 14px; color: #64748b;">${metric.name}</div>
            <div style="font-size: 24px; font-weight: bold; margin-top: 4px; color: #1e293b;">${metric.value}</div>
        `;
        
        summaryContainer.appendChild(card);
    }
}

const addConnectionButton = document.getElementById(
    "add-connection-btn"
);

addConnectionButton.addEventListener("click", async () => {

    if (selectedArchitectureId === null) {
        alert("Select an architecture first.");
        return;
    }

    const source = Number(
        document.getElementById("source-component").value
    );
    
    const target = Number(
        document.getElementById("target-component").value
    );
    
    await createConnection(
        selectedArchitectureId,
        source,
        target
    );
    
    await loadConnections(selectedArchitectureId);
    await loadGraph(selectedArchitectureId);
});

// Graph Visualisation

function renderGraph(graph) {
    const elements = [];

    const savedPositions =
    JSON.parse(
        localStorage.getItem(
            `graph-${selectedArchitectureId}`
        )
    ) || {};

    const icons = {
        load_balancer: "🔀",
        api_server:    "⚙️",
        database:      "🗃️",
        cache:         "🚀",
        message_queue: "📥",
        storage:       "📦",
        cdn:           "🌐"
    };

    for (const node of graph.nodes) {
        const icon = icons[node.component_type] || "🔹"; 
        
        elements.push({
            data: {
                id: String(node.id),
                label: `${icon} ${node.name}`,
                type: node.component_type
            },
        
            position:
                savedPositions[String(node.id)]
        });
    }

    for (const edge of graph.edges) {
        elements.push({
            data: {
                source: String(edge.source),
                target: String(edge.target)
            }
        });
    }

    document.getElementById("graph-view").innerHTML = ""

    const cy = cytoscape({
        container: document.getElementById("graph-view"),
        elements: elements,
        boxSelectionEnabled: false,
        autounselectify: false,
        style: [
            {
                selector: "node",
                style: {
                    width: 180,
                    height: 64,
                    shape: "round-rectangle",
                    "corner-radius": 8,
                    "background-color": "#2563eb",
                    "border-width": 1.5,
                    "border-color": "#e2e8f0",
                    "border-opacity": 0.2,
                    label: "data(label)",
                    color: "#ffffff",
                    "font-size": 13,
                    "font-weight": 600,
                    "font-family": "Inter, system-ui, sans-serif",
                    "text-valign": "center",
                    "text-halign": "center",
                    "text-wrap": "wrap",
                    "text-max-width": 150,
                    "text-margin-y": 0,
                    "overlay-opacity": 0,
                    "transition-property": "background-color, border-color, border-width",
                    "transition-duration": 0.2
                }
            },
            {
                selector: "node:selected",
                style: {
                    "border-width": 2.5,
                    "border-color": "#38bdf8",
                    "background-opacity": 0.95
                }
            },
            {
                selector: "edge",
                style: {
                    width: 2,
                    "line-color": "#94a3b8",
                    "curve-style": "taxi",
                    "taxi-direction": "vertical",
                    "taxi-turn": 24,
                    "target-arrow-shape": "triangle",
                    "target-arrow-color": "#94a3b8",
                    "arrow-scale": 1.2,
                    "ghost": "yes",
                    "ghost-offset-x": 0,
                    "ghost-offset-y": 1,
                    "ghost-opacity": 0.05,
                    "transition-property": "line-color, target-arrow-color, width",
                    "transition-duration": 0.15
                }
            },
            {
                selector: "edge.highlighted",
                style: {
                    width: 3,
                    "line-color": "#38bdf8",
                    "target-arrow-color": "#38bdf8"
                }
            },
            {
                selector: "node.dimmed",
                style: {
                    opacity: 0.35
                }
            },
            {
                selector: "edge.dimmed",
                style: {
                    opacity: 0.15
                }
            },
            { selector: 'node[type="database"]', style: { "background-color": "#ef4444" } },
            { selector: 'node[type="cache"]', style: { "background-color": "#f59e0b" } },
            { selector: 'node[type="load_balancer"]', style: { "background-color": "#10b981" } },
            { selector: 'node[type="message_queue"]', style: { "background-color": "#8b5cf6" } },
            { selector: 'node[type="storage"]', style: { "background-color": "#64748b" } },
            { selector: 'node[type="cdn"]', style: { "background-color": "#06b6d4" } }
        ],
        layout:
        Object.keys(savedPositions).length > 0
        ? {
            name: "preset"
          }
        : {
            name: "breadthfirst",
            directed: true,
            padding: 64,
            spacingFactor: 1.3,
            grid: false,
            nodeDimensionsIncludeLabels: true,
            animate: true,
            animationDuration: 400,
            fit: true
          },
        ready: function(evt) {
            evt.cy.fit();
        }
    });
    
    cy.on("tap", function(evt) {
        if (evt.target === cy) {
            cy.elements().removeClass("dimmed highlighted");
            cy.nodes().unselect();
            hideComponentDetails();
        }
    });
    
    cy.on("tap", "node", function(evt) {
        const targetNode = evt.target;
        
        cy.nodes().unselect();
        targetNode.select();
    
        const neighborhood = targetNode.closedNeighborhood();
        
        cy.elements().addClass("dimmed").removeClass("highlighted");
        neighborhood.removeClass("dimmed");
        targetNode.connectedEdges().removeClass("dimmed").addClass("highlighted");
    
        showComponentDetails(targetNode.data());
    });

    cy.on("dragfree", "node", () => {

        const positions = {};
    
        cy.nodes().forEach(node => {
    
            positions[node.id()] = {
                x: node.position("x"),
                y: node.position("y")
            };
    
        });
    
        localStorage.setItem(
            `graph-${selectedArchitectureId}`,
            JSON.stringify(positions)
        );
    });
}

async function loadGraph(architectureId) {
    const graph = await getGraph(architectureId);
    renderGraph(graph);
}

//Graph interaction

async function showComponentDetails(nodeData) {

    const panel =
        document.getElementById(
            "component-details"
        );

    // Formatted horizontally to fit perfectly in the footer bar below the graph
    panel.innerHTML = `
        <div style="display: flex; align-items: center; justify-content: space-between; gap: 16px; width: 100%;">
            <div style="display: flex; align-items: center; gap: 24px;">
                <div>
                    <span style="color: #64748b; font-size: 13px; font-weight: 500;">Component:</span>
                    <strong style="font-size: 15px; color: var(--text-primary); margin-left: 6px;">${nodeData.label}</strong>
                </div>
                <div>
                    <span style="color: #64748b; font-size: 13px; font-weight: 500;">Type:</span>
                    <span style="font-weight: 600; font-size: 11px; background: var(--primary-light); color: var(--primary); padding: 3px 8px; border-radius: 4px; text-transform: uppercase; margin-left: 6px;">
                        ${nodeData.type}
                    </span>
                </div>
                <div>
                    <span style="color: #64748b; font-size: 13px; font-weight: 500;">ID:</span>
                    <span style="font-weight: 600; font-size: 13px; color: var(--text-secondary); margin-left: 6px;">${nodeData.id}</span>
                </div>
            </div>
            
            <div style="display: flex; gap: 8px; flex-shrink: 0;">
                <button id="edit-selected-component" type="button" style="padding: 6px 14px; font-size: 12px; height: 32px; width: auto; font-weight: 600;">
                    Edit
                </button>
                <button id="delete-selected-component" type="button" style="padding: 6px 14px; font-size: 12px; height: 32px; width: auto; font-weight: 600; background: var(--danger-light); color: var(--danger);">
                    Delete
                </button>
            </div>
        </div>
    `;

    document
    .getElementById(
        "delete-selected-component"
    )
    .onclick = async () => {

        if (
            !confirm(
                "Delete component?"
            )
        ) {
            return;
        }

        await deleteComponent(
            Number(nodeData.id)
        );

        await loadComponents(
            selectedArchitectureId
        );

        await loadGraph(
            selectedArchitectureId
        );
    };

    document
    .getElementById(
        "edit-selected-component"
    )
    .onclick = async () => {

        const newName =
            prompt(
                "Component Name",
                nodeData.label
            );

        if (!newName) {
            return;
        }

        await updateComponent(
            Number(nodeData.id),
            newName,
            nodeData.type
        );

        await loadComponents(
            selectedArchitectureId
        );

        await loadGraph(
            selectedArchitectureId
        );
    };
}

//export feature
document.getElementById("export-architecture-btn").addEventListener("click", async () => {
    if (selectedArchitectureId === null) {
        alert("Select an architecture first");
        return;
    }

    try {
        const [architecture, components, connections] = await Promise.all([
            getArchitecture(selectedArchitectureId),
            getComponents(selectedArchitectureId),
            getConnections(selectedArchitectureId)
        ]);

        const exportData = {
            architecture,
            components,
            connections
        };

        const blob = new Blob([JSON.stringify(exportData, null, 2)], {
            type: "application/json"
        });

        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        
        a.href = url;
        a.download = `${architecture.name || "architecture"}.json`;
        a.style.display = "none";
        
        document.body.appendChild(a);
        a.click();
        
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
    } catch (error) {
        console.error("Export failed:", error);
        alert("Failed to export architecture data. Check console for details.");
    }
});

document
.getElementById(
    "import-architecture-btn"
)
.addEventListener(
    "click",
    async () => {

        const file =
            document
            .getElementById(
                "import-file"
            )
            .files[0];

        if (!file) {
            alert(
                "Select a JSON file"
            );
            return;
        }

        const text =
            await file.text();

        const data =
            JSON.parse(text);

        const architecture =
            await createArchitecture(
                data.architecture.name,
                data.architecture.description || ""
            );

        const componentMap = {};

        for (
            const component
            of data.components
        ) {

            const createdComponent =
                await createComponent(
                    architecture.id,
                    component.name,
                    component.component_type
                );

            componentMap[
                component.id
            ] = createdComponent.id;
        }

        for (
            const connection
            of data.connections
        ) {

            await createConnection(
                architecture.id,

                componentMap[
                    connection.source_component_id
                ],

                componentMap[
                    connection.target_component_id
                ]
            );
        }

        await loadArchitectures();

        alert(
            "Architecture imported successfully!"
        );
    }
);



document.getElementById("tab-heuristics").addEventListener("click", () => switchAnalysisTab("heuristics"));
document.getElementById("tab-ai-analysis").addEventListener("click", () => switchAnalysisTab("ai-analysis"));

function switchAnalysisTab(tabName) {
    document.querySelectorAll(".tab-btn").forEach(btn => btn.classList.remove("active"));
    document.querySelectorAll(".tab-content").forEach(content => content.classList.remove("active"));
    
    document.getElementById(`tab-${tabName}`).classList.add("active");
    document.getElementById(`content-${tabName}`).classList.add("active");
}

const runAIAnalysisBtn = document.getElementById("run-ai-analysis-btn");

runAIAnalysisBtn.addEventListener("click", async () => {
    if (selectedArchitectureId === null) {
        alert("Please select an architecture first.");
        return;
    }

    const container = document.getElementById("ai-analysis-container");
    
    container.innerHTML = `
        <div class="skeleton-loader">
            <div class="skeleton-item skeleton-gauge-box"></div>
            <div class="skeleton-item skeleton-text-line"></div>
            <div class="skeleton-item skeleton-text-line"></div>
            <div class="skeleton-item skeleton-text-line short"></div>
            <div class="skeleton-item skeleton-text-line"></div>
        </div>
    `;
    
    runAIAnalysisBtn.disabled = true;
    runAIAnalysisBtn.textContent = "Analyzing Pipeline...";

    try {
        const data = await getAIAnalysis(selectedArchitectureId);
        
        container.innerHTML = `
            <div class="ai-response-wrapper">
                
                <div class="score-meters-row" style="display: flex; gap: 12px; margin-bottom: 16px;">
                    <div class="score-card" style="flex: 1; background: #f8fafc; padding: 12px; border-radius: 8px; border: 1px solid #e2e8f0;">
                        <div style="font-size: 12px; color: #64748b; font-weight: 500;">Reliability</div>
                        <div style="font-size: 8px; font-weight: bold; margin: 4px 0;" class="${getScoreColorClass(data.reliability.score)}">${data.reliability.score}/100</div>
                        <p style="font-size: 11px; color: #475569; margin: 0; line-height: 1.4;">${data.reliability.reason}</p>
                    </div>
                    
                    <div class="score-card" style="flex: 1; background: #f8fafc; padding: 12px; border-radius: 8px; border: 1px solid #e2e8f0;">
                        <div style="font-size: 12px; color: #64748b; font-weight: 500;">Scalability</div>
                        <div style="font-size: 8px; font-weight: bold; margin: 4px 0;" class="${getScoreColorClass(data.scalability.score)}">${data.scalability.score}/100</div>
                        <p style="font-size: 11px; color: #475569; margin: 0; line-height: 1.4;">${data.scalability.reason}</p>
                    </div>
                </div>

                <div style="margin-bottom: 16px;">
                    <h4 style="font-size: 14px; font-weight: 700; margin-bottom: 4px; color: #0f172a;">Overview Summary</h4>
                    <p style="font-size: 13px; color: #334155; line-height: 1.5; margin: 0;">${data.summary}</p>
                </div>

                <div style="margin-bottom: 12px;">
                    <h4 style="font-size: 13px; font-weight: 700; color: #0f172a; margin-bottom: 6px;">Risks & Warnings</h4>
                    <ul style="padding-left: 16px; margin: 0; font-size: 13px; color: #334155;">
                        ${data.risks.map(r => `<li style="margin-bottom: 4px;">${r}</li>`).join("")}
                    </ul>
                </div>

                <div>
                    <h4 style="font-size: 13px; font-weight: 700; color: #0f172a; margin-bottom: 6px;">Recommendations</h4>
                    <ul style="padding-left: 16px; margin: 0; font-size: 13px; color: #334155;">
                        ${data.recommendations.map(rec => `<li style="margin-bottom: 4px;">${rec}</li>`).join("")}
                    </ul>
                </div>

            </div>
        `;
    } catch (error) {
        console.error(error);
        container.innerHTML = `<p class="placeholder-text" style="color: #ef4444;">Failed to run AI critique loop. Ensure database connection is active.</p>`;
    } finally {
        runAIAnalysisBtn.disabled = false;
        runAIAnalysisBtn.textContent = "Generate AI Review";
    }
});

function getScoreColorClass(score) {
    if (score >= 75) return "color-high";
    if (score >= 40) return "color-medium";
    return "color-low";
}