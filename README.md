# N'Ko Lab Studio Equipment Planner

An interactive budget planning application for the N'Ko Lab recording studio project.

## Overview

This Streamlit application helps the N'Ko Lab team plan their studio equipment purchases by:

- Managing a comprehensive equipment list across multiple categories
- Tracking prices, quantities, and priorities for each item
- Converting between USD and Guinean Francs (GNF)
- Visualizing budget distribution and analyzing spending
- Saving and loading budget planning sessions
- Exporting data for reporting and procurement

## Installation

1. Install Python 3.8 or higher

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

```bash
streamlit run studio_planner_app.py
```

The app will open in your default web browser at `http://localhost:8501`

## Features

### 1. Equipment Management
- **Comprehensive List**: Pre-loaded with 60+ items across 14 categories
- **Editable Fields**: Price, quantity, priority level, notes, and image URLs
- **Include/Exclude**: Toggle items to include or exclude from budget
- **Priority Levels**: Essential, Important, or Optional classification

### 2. Search and Filtering
- **Text Search**: Find items quickly by name
- **Category Filter**: View specific equipment categories
- **Priority Filter**: Focus on essential, important, or optional items

### 3. Budget Analysis
- **Real-time Calculations**: Automatic totals in both USD and GNF
- **Budget Tracking**: Set a budget limit and track spending
- **Budget Alerts**: Visual warnings when approaching or exceeding budget
- **Priority Breakdown**: See cost distribution by priority level
- **Top Items**: Identify the most expensive items

### 4. Visualizations
- **Priority Distribution**: Pie chart showing budget allocation by priority
- **Category Breakdown**: Bar chart and detailed tables by category
- **Progress Indicators**: Visual budget usage tracking

### 5. Data Persistence
- **Save/Load**: Preserve your budget planning across sessions
- **Auto-save**: Data saved as JSON file (`studio_budget.json`)
- **Export Options**: Download budget as CSV, JSON, or text summary

### 6. Multi-currency Support
- **Flexible Exchange Rate**: Adjustable USD to GNF conversion
- **Dual Display**: All costs shown in both currencies

## Usage Guide

### Getting Started

1. **Set Your Parameters** (Sidebar)
   - Adjust the USD to GNF exchange rate
   - Set your maximum budget limit

2. **Review Equipment List** (Equipment List Tab)
   - Browse pre-loaded items
   - Use search and filters to find specific items
   - Edit prices and quantities
   - Check/uncheck items to include in budget
   - Add notes or image URLs

3. **Analyze Budget** (Budget Analysis Tab)
   - View spending by priority level
   - Identify most expensive items
   - Check budget usage percentage

4. **Review Categories** (Category Breakdown Tab)
   - See detailed breakdown by equipment category
   - Expand categories to view individual items
   - Understand spending patterns

5. **Export Data** (Export Tab)
   - Download budget as CSV for spreadsheets
   - Export JSON for data integration
   - Generate text summary for reports

### Saving Your Work

1. Click **Save Data** in the sidebar to preserve your budget
2. Click **Load Data** to restore a previously saved budget
3. Data is saved to `studio_budget.json` in the same directory

### Tips

- Start by entering prices for "Essential" items first
- Use the priority system to create different budget scenarios
- Add notes to remember supplier information or alternatives
- Export regularly to share with team members
- Set a realistic budget limit to track spending

## Equipment Categories

The app includes items across these categories:

- **Camera**: Main camera body, lenses, and accessories
- **Camera Power**: Batteries and power solutions
- **Camera Media**: Storage cards and cleaning supplies
- **Teleprompter**: Teleprompter system and accessories
- **Lighting**: Studio lights, stands, and modifiers
- **Audio**: Microphones, interface, headphones, and cables
- **Computer**: Laptop and peripherals
- **Editing Essentials**: Storage, backup, and connectivity
- **Furniture**: Desk, chairs, and storage
- **Accessories**: Mounting and convenience items
- **Cables & Power**: Power strips, cables, and management
- **Misc**: Cleaning and maintenance
- **Acoustics**: Sound treatment panels
- **Decoration**: Studio aesthetics and branding

## Data Files

- `studio_planner_app.py`: Main application file
- `requirements.txt`: Python dependencies
- `studio_budget.json`: Saved budget data (created after first save)

## Customization

### Adding New Items

Edit the `get_initial_data()` function in the app to add new equipment items with this format:

```python
{"Category": "Category Name", "Item": "Item Name", "Link": "URL", "Priority": "Essential/Important/Optional"}
```

### Modifying Categories

Categories are automatically generated from the equipment list. Add new categories by including them in new items.

### Changing Default Values

Modify these session state initializations at the top of the app:

```python
st.session_state.exchange_rate = 9000.0  # Default exchange rate
st.session_state.budget_limit = 50000.0  # Default budget limit
```

## Support

For questions about the N'Ko Lab project, visit: [Your N'Ko Lab website or contact]

## About N'Ko Lab

The N'Ko Lab is dedicated to making practical knowledge, literacy, and economic empowerment accessible to everyone—especially people in West Africa who speak Mande languages. This studio planning tool supports the creation of a modern video production facility to produce educational content in N'Ko and local languages.

## License

[Specify your license here]


