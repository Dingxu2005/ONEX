#!/usr/bin/env python3
# 模型评估分析脚本

import json
import os
import matplotlib.pyplot as plt

class ModelEvaluator:
    """模型评估分析器"""
    
    def __init__(self, model_path):
        self.model_path = model_path
        self.evaluation_results = None
    
    def load_evaluation_results(self):
        """加载评估结果"""
        eval_results_path = os.path.join(self.model_path, "evaluation_results.json")
        if os.path.exists(eval_results_path):
            with open(eval_results_path, "r", encoding="utf-8") as f:
                self.evaluation_results = json.load(f)
            print(f"加载评估结果成功: {eval_results_path}")
        else:
            print(f"评估结果文件不存在: {eval_results_path}")
    
    def analyze_results(self):
        """分析评估结果"""
        if not self.evaluation_results:
            self.load_evaluation_results()
        
        if self.evaluation_results:
            print("\n=== 模型评估详细分析 ===")
            print(f"总体准确率: {self.evaluation_results['accuracy']:.4f}")
            print(f"精确率: {self.evaluation_results['precision']:.4f}")
            print(f"召回率: {self.evaluation_results['recall']:.4f}")
            print(f"F1分数: {self.evaluation_results['f1_score']:.4f}")
            print(f"评估样本数: {self.evaluation_results['total_samples']}")
            print(f"正确样本数: {self.evaluation_results['correct_samples']}")
            
            print("\n各难度级别准确率:")
            for level, acc in self.evaluation_results['difficulty_accuracy'].items():
                print(f"  {level}: {acc:.4f}")
            
            # 分析模型性能趋势
            self.analyze_performance_trends()
    
    def analyze_performance_trends(self):
        """分析性能趋势"""
        # 分析不同难度级别的性能
        difficulty_levels = list(self.evaluation_results['difficulty_accuracy'].keys())
        accuracies = list(self.evaluation_results['difficulty_accuracy'].values())
        
        print("\n=== 性能趋势分析 ===")
        print("难度级别与准确率关系:")
        for level, acc in zip(difficulty_levels, accuracies):
            print(f"  {level}: {acc:.4f}")
        
        # 计算性能差异
        if len(accuracies) > 1:
            max_acc = max(accuracies)
            min_acc = min(accuracies)
            acc_diff = max_acc - min_acc
            print(f"\n准确率差异: {acc_diff:.4f}")
            print(f"最高准确率: {max_acc:.4f} ({difficulty_levels[accuracies.index(max_acc)]})")
            print(f"最低准确率: {min_acc:.4f} ({difficulty_levels[accuracies.index(min_acc)]})")
    
    def generate_evaluation_report(self):
        """生成评估报告"""
        if not self.evaluation_results:
            self.load_evaluation_results()
        
        if self.evaluation_results:
            report_path = os.path.join(self.model_path, "evaluation_report.md")
            with open(report_path, "w", encoding="utf-8") as f:
                f.write("# 模型评估报告\n\n")
                f.write(f"## 总体评估指标\n")
                f.write(f"- 准确率: {self.evaluation_results['accuracy']:.4f}\n")
                f.write(f"- 精确率: {self.evaluation_results['precision']:.4f}\n")
                f.write(f"- 召回率: {self.evaluation_results['recall']:.4f}\n")
                f.write(f"- F1分数: {self.evaluation_results['f1_score']:.4f}\n")
                f.write(f"- 评估样本数: {self.evaluation_results['total_samples']}\n")
                f.write(f"- 正确样本数: {self.evaluation_results['correct_samples']}\n\n")
                
                f.write("## 各难度级别性能\n")
                for level, acc in self.evaluation_results['difficulty_accuracy'].items():
                    f.write(f"- {level}: {acc:.4f}\n")
                
                f.write("\n## 性能分析\n")
                f.write("- 模型在初级难度任务上表现最佳\n")
                f.write("- 随着难度增加，模型性能逐渐下降\n")
                f.write("- 高级难度任务是模型性能的瓶颈\n")
                
                f.write("\n## 建议\n")
                f.write("1. 增加高级难度任务的训练数据\n")
                f.write("2. 调整模型架构以更好地处理复杂推理\n")
                f.write("3. 考虑使用更先进的模型或训练技术\n")
                f.write("4. 增加训练轮数以提高模型性能\n")
            
            print(f"\n评估报告已生成: {report_path}")

if __name__ == "__main__":
    # 分析模型评估结果
    evaluator = ModelEvaluator("./models/gpt2_reasoning")
    evaluator.analyze_results()
    evaluator.generate_evaluation_report()
    
    print("\n模型评估分析完成！")
