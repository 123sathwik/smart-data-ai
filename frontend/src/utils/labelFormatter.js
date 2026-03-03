/**
 * Utility to format raw SQL labels into human-readable business terms.
 */
export const formatLabel = (label) => {
    if (!label) return 'Metric';

    let cleanLabel = label.toUpperCase();

    // Mapping patterns
    const patterns = [
        { regex: /COUNT\(PATIENT_ID\)/i, replacement: 'Total Patients' },
        { regex: /AVG\(GLUCOSE_LEVEL\)/i, replacement: 'Average Glucose Level' },
        { regex: /AVG\(BLOOD_PRESSURE\)/i, replacement: 'Average Blood Pressure' },
        { regex: /AVG\(CHOLESTEROL\)/i, replacement: 'Average Cholesterol' },
        { regex: /SUM\(BILL_AMOUNT\)/i, replacement: 'Total Revenue' },
        { regex: /AVG\(AGE\)/i, replacement: 'Average Age' },
        { regex: /COUNT\(DISEASE\)/i, replacement: 'Disease Prevalence' },
        { regex: /COUNT\(ADMISSION_ID\)/i, replacement: 'Total Admissions' },
        { regex: /AVG\(STAY_DURATION\)/i, replacement: 'Avg length of stay' },
        { regex: /RECOVERED/i, replacement: 'Recovered Patients' },
        { regex: /REFERRED/i, replacement: 'Referred Patients' },
        { regex: /COUNT\(\*\)/i, replacement: 'Total Records' },
        { regex: /COUNT/i, replacement: 'Total' },
        { regex: /AVG/i, replacement: 'Average' },
        { regex: /SUM/i, replacement: 'Sum' },
    ];

    for (const pattern of patterns) {
        if (pattern.regex.test(cleanLabel)) {
            return pattern.replacement;
        }
    }

    // Capitalize and replace underscores
    return label
        .replace(/_/g, ' ')
        .toLowerCase()
        .split(' ')
        .map(word => word.charAt(0).toUpperCase() + word.slice(1))
        .join(' ');
};
