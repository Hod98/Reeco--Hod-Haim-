#!/usr/bin/env python3
"""
Simple runner script for Sysco Data Analysis
"""

import sys
import os
import subprocess

def run_analysis():
    """Run the analysis using the virtual environment"""
    # Path to the virtual environment
    venv_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'analysis_env')
    python_path = os.path.join(venv_path, 'bin', 'python3')
    
    # Path to the analyzer script
    analyzer_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data_analyzer.py')
    
    print("🚀 Running Sysco Data Analysis with virtual environment...")
    
    try:
        # Run the analyzer script with the virtual environment
        result = subprocess.run([python_path, analyzer_path], 
                              capture_output=True, text=True, cwd=os.getcwd())
        
        if result.returncode == 0:
            print(result.stdout)
            print("\n✅ Analysis Complete!")
            print("📁 Check the 'analysis_output/' directory for:")
            print("   - category_analysis.png")
            print("   - brand_analysis.png") 
            print("   - data_completeness.png")
            print("   - business_dashboard.png")
            print("   - business_dashboard.html")
            print("   - business_analysis_report.md")
        else:
            print("❌ Analysis failed:")
            print(result.stderr)
            
    except Exception as e:
        print(f"❌ Error running analysis: {e}")
        print("Please ensure the virtual environment is set up correctly.")

if __name__ == "__main__":
    run_analysis() 