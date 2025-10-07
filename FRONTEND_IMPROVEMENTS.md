# Frontend Improvements - What-If Scenario Component

## 🎯 **Objective Achieved**

The frontend has been completely redesigned to only show parameters that the AI model is actually trained on, providing a much better user experience with predefined suggestions and intelligent parameter selection.

## 🔄 **Key Changes Made**

### 1. **New API Endpoint**
- **Endpoint**: `GET /api/v1/scenarios/ml/parameters/`
- **Purpose**: Provides model-specific parameters and their statistical ranges
- **Features**:
  - Parameter metadata (name, description, unit, category)
  - Statistical ranges (min, max, mean, median, quartiles)
  - Predefined scenario suggestions
  - Parameter categorization (Pricing, Volume, Costs, Market)

### 2. **Frontend Component Redesign**

#### **Before (Manual Input)**
- Hardcoded parameter fields
- No guidance on valid ranges
- Manual value entry for all parameters
- No context about what the model expects

#### **After (AI-Guided)**
- **Quick Scenario Suggestions**: Pre-built scenarios users can select
- **Dynamic Parameter Display**: Only shows parameters the model is trained on
- **Statistical Guidance**: Shows valid ranges and typical values
- **Categorized Parameters**: Organized by type (Pricing, Volume, Costs, Market)
- **Smart Defaults**: Suggests conservative, moderate, and aggressive values

### 3. **User Experience Improvements**

#### **Scenario Suggestions**
Users can now click on predefined scenarios:
- **Cost Optimization**: Reduce operational costs (-15% labor, -10% utilities, etc.)
- **Price Increase**: Boost revenue through price increases (+20% sale price)
- **Volume Expansion**: Increase production volume (+30% quantity)
- **Market Volatility**: Simulate market fluctuations (+25% chrome price)
- **Efficiency Improvement**: Optimize operations (-10% costs, +20% volume)

#### **Parameter Interface**
- **Visual Categories**: Parameters grouped by type with color coding
- **Range Information**: Shows min/max values for each parameter
- **Descriptions**: Clear explanations of what each parameter affects
- **Percentage Input**: Easy percentage-based adjustments
- **Real-time Validation**: Ensures values are within model's training range

## 📊 **Model Parameters Available**

### **Pricing Parameters**
- **Sale Price per KG**: R1,803 - R3,996 (ZAR/KG)
- **Cost Price per KG**: R763 - R2,999 (ZAR/KG)

### **Volume Parameters**
- **Quantity (KG)**: 1,024 - 10,000 (KG)

### **Cost Parameters**
- **Labor Expense**: R110 - R2,479 (ZAR)
- **Utilities Expense**: R5,001 - R9,992 (ZAR)
- **Maintenance Expense**: R2,010 - R11,964 (ZAR)
- **Chemicals Expense**: R1,005 - R6,942 (ZAR)
- **Admin Expense**: R502 - R2,298 (ZAR)

### **Market Parameters**
- **Chrome Ore Price**: R2,128 - R3,669 (ZAR/tonne)

## 🎨 **UI/UX Features**

### **Smart Suggestions**
```javascript
// Users can click on predefined scenarios
applySuggestion('cost_optimization') // Applies -15% labor, -10% utilities, etc.
```

### **Dynamic Parameter Display**
```javascript
// Only shows parameters the model is trained on
{Object.entries(modelParameters.parameters).map(([paramKey, paramInfo]) => (
  <ParameterInput 
    key={paramKey}
    parameter={paramInfo}
    value={getParameterValue(paramKey)}
    onChange={(value) => updateParameterValue(paramKey, value)}
  />
))}
```

### **Statistical Guidance**
- Shows parameter ranges from training data
- Displays mean, median, and quartile values
- Provides context for realistic adjustments

## 🔧 **Technical Implementation**

### **Backend Changes**
1. **New View**: `ModelParametersView` in `scenarios/views.py`
2. **URL Route**: Added `/ml/parameters/` endpoint
3. **Data Processing**: Calculates statistics from ML model's training data
4. **Scenario Suggestions**: Predefined business scenarios with realistic parameters

### **Frontend Changes**
1. **State Management**: Added `modelParameters` and `selectedSuggestion` state
2. **API Integration**: Fetches parameters from new endpoint
3. **Component Logic**: Dynamic parameter rendering based on model capabilities
4. **User Interactions**: Click-to-apply suggestions and parameter adjustments

## 🎯 **Benefits**

### **For Users**
- **No Guesswork**: Only relevant parameters are shown
- **Guided Experience**: Predefined scenarios for common use cases
- **Realistic Values**: Parameters based on actual training data
- **Better Results**: Ensures inputs are within model's capabilities

### **For Developers**
- **Maintainable**: Dynamic parameter loading from ML model
- **Extensible**: Easy to add new parameters or scenarios
- **Consistent**: Single source of truth for parameter definitions
- **Testable**: Clear separation of concerns

## 🚀 **Usage Example**

1. **User visits What-If Scenario page**
2. **Sees Quick Scenario Suggestions** (Cost Optimization, Price Increase, etc.)
3. **Clicks on "Cost Optimization"** → Auto-fills with -15% labor, -10% utilities, etc.
4. **Adjusts individual parameters** using the guided interface
5. **Creates scenario** with confidence that all inputs are valid
6. **Runs analysis** and gets accurate ML-powered predictions

## 📈 **Impact**

- **Reduced User Errors**: No more invalid parameter combinations
- **Faster Scenario Creation**: Pre-built suggestions save time
- **Better Predictions**: All inputs are within model's training range
- **Improved UX**: Clear guidance and visual feedback
- **Higher Adoption**: Easier to use means more users will try it

---

**Status**: ✅ **COMPLETE**
**User Experience**: 🎯 **DRAMATICALLY IMPROVED**
**Model Integration**: 🤖 **FULLY OPTIMIZED** 