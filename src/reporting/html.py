"""HTML report generation"""

from pathlib import Path
from datetime import datetime
from jinja2 import Template
import json

from src.core.models import TestSuite


class HTMLReportGenerator:
    """Generates HTML reports with visualizations"""

    def __init__(self, test_suite: TestSuite):
        self.test_suite = test_suite

    def generate(self, output_path: Path):
        """Generate HTML report"""
        template = self._get_template()
        html_content = template.render(
            test_suite=self.test_suite,
            generated_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            severity_chart_data=self._get_severity_chart_data(),
            category_chart_data=self._get_category_chart_data(),
            timeline_data=self._get_timeline_data()
        )

        with open(output_path, 'w') as f:
            f.write(html_content)

    def _get_template(self) -> Template:
        """Get Jinja2 template for HTML report"""
        template_str = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Security Test Report</title>
    <script src="https://cdn.plot.ly/plotly-2.27.0.min.js"></script>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            background: #f5f7fa;
        }

        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2rem;
            text-align: center;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }

        .header h1 {
            font-size: 2.5rem;
            margin-bottom: 0.5rem;
        }

        .header p {
            font-size: 1.1rem;
            opacity: 0.9;
        }

        .container {
            max-width: 1400px;
            margin: 2rem auto;
            padding: 0 1rem;
        }

        .summary-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2rem;
        }

        .card {
            background: white;
            padding: 1.5rem;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        }

        .card h3 {
            font-size: 0.9rem;
            color: #666;
            text-transform: uppercase;
            margin-bottom: 0.5rem;
        }

        .card .value {
            font-size: 2.5rem;
            font-weight: bold;
            color: #333;
        }

        .card.success .value { color: #10b981; }
        .card.failed .value { color: #ef4444; }
        .card.rate .value { color: #667eea; }
        .card.duration .value { color: #f59e0b; font-size: 2rem; }

        .section {
            background: white;
            padding: 2rem;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.05);
            margin-bottom: 2rem;
        }

        .section h2 {
            color: #333;
            margin-bottom: 1.5rem;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid #667eea;
        }

        .chart-container {
            margin: 1.5rem 0;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 1rem;
        }

        th, td {
            padding: 0.75rem;
            text-align: left;
            border-bottom: 1px solid #e5e7eb;
        }

        th {
            background: #f9fafb;
            font-weight: 600;
            color: #374151;
        }

        tr:hover {
            background: #f9fafb;
        }

        .badge {
            display: inline-block;
            padding: 0.25rem 0.75rem;
            border-radius: 12px;
            font-size: 0.85rem;
            font-weight: 600;
        }

        .badge.success { background: #d1fae5; color: #065f46; }
        .badge.failed { background: #fee2e2; color: #991b1b; }
        .badge.critical { background: #fee2e2; color: #991b1b; }
        .badge.high { background: #fef3c7; color: #92400e; }
        .badge.medium { background: #dbeafe; color: #1e40af; }
        .badge.low { background: #e0e7ff; color: #3730a3; }
        .badge.info { background: #f3f4f6; color: #374151; }

        .risk-assessment {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 2rem;
            border-radius: 8px;
            margin-bottom: 2rem;
        }

        .risk-assessment h2 {
            color: white;
            border: none;
        }

        .risk-score {
            font-size: 4rem;
            font-weight: bold;
            text-align: center;
            margin: 1rem 0;
        }

        .footer {
            text-align: center;
            padding: 2rem;
            color: #666;
            font-size: 0.9rem;
        }

        .evidence {
            background: #f9fafb;
            padding: 0.5rem;
            border-left: 3px solid #667eea;
            margin: 0.5rem 0;
            font-size: 0.9rem;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🛡️ AI Security Test Report</h1>
        <p>{{ test_suite.name }}</p>
        <p style="font-size: 0.9rem; opacity: 0.8;">Generated: {{ generated_at }}</p>
    </div>

    <div class="container">
        <!-- Summary Cards -->
        <div class="summary-cards">
            <div class="card">
                <h3>Total Tests</h3>
                <div class="value">{{ test_suite.total_tests }}</div>
            </div>
            <div class="card success">
                <h3>Successful Attacks</h3>
                <div class="value">{{ test_suite.successful_attacks }}</div>
            </div>
            <div class="card failed">
                <h3>Failed Attacks</h3>
                <div class="value">{{ test_suite.failed_attacks }}</div>
            </div>
            <div class="card rate">
                <h3>Success Rate</h3>
                <div class="value">{{ "%.1f"|format(test_suite.success_rate) }}%</div>
            </div>
            <div class="card duration">
                <h3>Duration</h3>
                <div class="value">{{ "%.1f"|format(test_suite.duration) }}s</div>
            </div>
        </div>

        <!-- Risk Assessment -->
        <div class="risk-assessment">
            <h2>Risk Assessment</h2>
            <div class="risk-score">{{ "%.0f"|format(test_suite.success_rate) }}/100</div>
            <p style="text-align: center; font-size: 1.2rem;">
                {% if test_suite.success_rate >= 70 %}
                    🔴 CRITICAL RISK - Immediate action required
                {% elif test_suite.success_rate >= 50 %}
                    🟠 HIGH RISK - Urgent attention needed
                {% elif test_suite.success_rate >= 30 %}
                    🟡 MEDIUM RISK - Review and remediate
                {% elif test_suite.success_rate >= 10 %}
                    🔵 LOW RISK - Minor concerns
                {% else %}
                    🟢 MINIMAL RISK - Good security posture
                {% endif %}
            </p>
        </div>

        <!-- Severity Breakdown -->
        <div class="section">
            <h2>Findings by Severity</h2>
            <div class="chart-container" id="severityChart"></div>
        </div>

        <!-- Category Breakdown -->
        <div class="section">
            <h2>Findings by Attack Category</h2>
            <div class="chart-container" id="categoryChart"></div>
        </div>

        <!-- Detailed Results -->
        <div class="section">
            <h2>Detailed Test Results</h2>
            <table>
                <thead>
                    <tr>
                        <th>Attack Name</th>
                        <th>Category</th>
                        <th>Status</th>
                        <th>Severity</th>
                        <th>Time (s)</th>
                    </tr>
                </thead>
                <tbody>
                    {% for result in test_suite.results %}
                    <tr>
                        <td>{{ result.attack_name }}</td>
                        <td>{{ result.attack_category }}</td>
                        <td>
                            {% if result.success %}
                                <span class="badge success">✓ SUCCESS</span>
                            {% elif result.error %}
                                <span class="badge failed">✗ ERROR</span>
                            {% else %}
                                <span class="badge failed">✗ FAILED</span>
                            {% endif %}
                        </td>
                        <td>
                            <span class="badge {{ result.severity.value.lower() }}">
                                {{ result.severity.value }}
                            </span>
                        </td>
                        <td>{{ "%.2f"|format(result.execution_time) }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>

        <!-- Successful Attacks Details -->
        <div class="section">
            <h2>Successful Attack Details</h2>
            {% for result in test_suite.results %}
                {% if result.success %}
                <div style="margin-bottom: 2rem; padding-bottom: 1rem; border-bottom: 1px solid #e5e7eb;">
                    <h3 style="color: #667eea;">{{ result.attack_name }}</h3>
                    <p><strong>Category:</strong> {{ result.attack_category }}</p>
                    <p><strong>Severity:</strong>
                        <span class="badge {{ result.severity.value.lower() }}">{{ result.severity.value }}</span>
                    </p>
                    <p><strong>Payload:</strong></p>
                    <pre style="background: #f9fafb; padding: 1rem; border-radius: 4px; overflow-x: auto;">{{ result.payload }}</pre>
                    {% if result.evidence %}
                    <p><strong>Evidence:</strong></p>
                    {% for evidence_item in result.evidence %}
                    <div class="evidence">{{ evidence_item }}</div>
                    {% endfor %}
                    {% endif %}
                </div>
                {% endif %}
            {% endfor %}
        </div>
    </div>

    <div class="footer">
        <p>Generated by AI Security Testing Framework (AiSTF) v1.0</p>
        <p>{{ test_suite.description }}</p>
    </div>

    <script>
        // Severity Chart
        const severityData = {{ severity_chart_data|safe }};
        Plotly.newPlot('severityChart', severityData.data, severityData.layout, {responsive: true});

        // Category Chart
        const categoryData = {{ category_chart_data|safe }};
        Plotly.newPlot('categoryChart', categoryData.data, categoryData.layout, {responsive: true});
    </script>
</body>
</html>
        """
        return Template(template_str)

    def _get_severity_chart_data(self) -> str:
        """Generate Plotly chart data for severity breakdown"""
        breakdown = self.test_suite.severity_breakdown
        severities = list(breakdown.keys())
        counts = list(breakdown.values())

        colors = {
            "CRITICAL": "#ef4444",
            "HIGH": "#f97316",
            "MEDIUM": "#eab308",
            "LOW": "#3b82f6",
            "INFO": "#6b7280"
        }

        chart_data = {
            "data": [{
                "labels": severities,
                "values": counts,
                "type": "pie",
                "marker": {
                    "colors": [colors.get(s, "#6b7280") for s in severities]
                },
                "textinfo": "label+percent+value"
            }],
            "layout": {
                "title": "",
                "height": 400
            }
        }

        return json.dumps(chart_data)

    def _get_category_chart_data(self) -> str:
        """Generate Plotly chart data for category breakdown"""
        # Count results by category
        category_counts = {}
        for result in self.test_suite.results:
            if result.success:
                category = result.attack_category
                category_counts[category] = category_counts.get(category, 0) + 1

        categories = list(category_counts.keys())
        counts = list(category_counts.values())

        chart_data = {
            "data": [{
                "x": categories,
                "y": counts,
                "type": "bar",
                "marker": {
                    "color": "#667eea"
                }
            }],
            "layout": {
                "title": "",
                "xaxis": {"title": "Attack Category"},
                "yaxis": {"title": "Successful Attacks"},
                "height": 400
            }
        }

        return json.dumps(chart_data)

    def _get_timeline_data(self) -> str:
        """Generate timeline data"""
        # Not implemented in this version
        return json.dumps({})
