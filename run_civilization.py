#!/usr/bin/env python3
import sys
import time
import random
import datetime
from dataclasses import dataclass

# --- 尝试导入核心模块 ---
# 确保你的目录结构如下:
# /recursion_core/chi_calculator.py
# /sunset_engine/integration.py
try:
    from recursion_core.chi_calculator import CHICalculator, SystemState
    from sunset_engine.integration import IntegratedSunsetEngine, ImpactOracle, Regulation
except ImportError as e:
    print(f"⚠️  启动失败: 找不到核心模块。请确保 file manifest 中的文件已创建。")
    print(f"错误信息: {e}")
    sys.exit(1)

# --- 辅助工具类 ---
class Color:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def typing_print(text, delay=0.01):
    """模拟老式终端的打字机效果"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# --- 模拟世界状态生成器 ---
class WorldSimulator:
    def __init__(self):
        # 初始状态：现代工业文明晚期 (高能耗、高噪音)
        self.current_state = SystemState(
            maintenance_energy=800, 
            total_energy_out=1000, 
            consensus_info=10, 
            noise_info=90,
            options_created=5,
            options_destroyed=20
        )
        self.year = 2025

    def evolve(self, years=1, active_regulations=[]):
        """
        根据当前生效的规则，模拟世界的演化
        """
        self.year += years
        
        # 基础趋势：如果没有干预，熵增导致系统恶化
        self.current_state.maintenance_energy *= 1.02  # 维护成本每年自增 2%
        self.current_state.noise_info *= 1.05          # 噪音每年增加 5%
        
        # 规则干预效果 (简化模拟)
        for reg in active_regulations:
            if reg.target_metric == "RUI":
                # 针对效率的规则，降低维护成本
                self.current_state.maintenance_energy *= 0.95
            elif reg.target_metric == "CSI":
                # 针对信息的规则，降低噪音
                self.current_state.noise_info *= 0.8
                self.current_state.consensus_info *= 1.1
            elif reg.target_metric == "FFI":
                # 针对未来的规则，增加选择
                self.current_state.options_created += 10

        # 钳制数值防止溢出
        self.current_state.maintenance_energy = min(self.current_state.maintenance_energy, self.current_state.total_energy_out)
        
        return self.current_state

# --- CLI 主程序 ---
class CivilizationCLI:
    def __init__(self):
        self.calc = CHICalculator()
        self.oracle = ImpactOracle(self.calc)
        self.engine = IntegratedSunsetEngine(self.oracle)
        self.world = WorldSimulator()
        
        # 记录上一周期的状态用于审计归因
        self.history_state = self.world.current_state

    def boot_sequence(self):
        print(Color.HEADER + r"""
   _____ _       _ _  ______                          
  / ____(_)     (_) |/ / __ \                         
 | |     ___   ___| ' / |  | |___                     
 | |    | \ \ / / |  <| |  | / __|                    
 | |____| |\ V /| | . \ |__| \__ \                    
  \_____|_| \_/ |_|_|\_\____/|___/ V5.0 EXPERIMENTAL  
        """ + Color.ENDC)
        time.sleep(0.5)
        typing_print("[KERNEL] Loading PURE Equation Solvers...", 0.02)
        typing_print("[KERNEL] Initializing Sunset Engine...", 0.02)
        typing_print(f"[SYSTEM] Date: {datetime.date.today()}", 0.02)
        typing_print("[SYSTEM] Civilization State: CONNECTED.", 0.02)
        print("-" * 50)

    def print_dashboard(self):
        report = self.calc.compute_score(self.world.current_state)
        chi = report['CHI_Score']
        
        # 颜色编码
        color = Color.GREEN if chi > 0.7 else (Color.WARNING if chi > 0.5 else Color.FAIL)
        
        print(f"\n{Color.BOLD}╔════════════════ PLANETARY DASHBOARD [{self.world.year}] ══════════════╗{Color.ENDC}")
        print(f"║  CHI Score (健康指数) : {color}{chi:.3f}{Color.ENDC} ({report['Diagnosis']})")
        print(f"║  RUI (资源利用率)     : {report['Components']['RUI']:.3f} (Lower is better)")
        print(f"║  CSI (文明稳定度)     : {report['Components']['CSI']:.3f}")
        print(f"║  Active Regulations   : {len(self.engine.registry)}")
        print(f"╚════════════════════════════════════════════════════════════╝")

    def run(self):
        self.boot_sequence()
        
        while True:
            self.print_dashboard()
            print(f"\n{Color.CYAN}Commands:{Color.ENDC}")
            print("  [n]ext     - 时间推进 1 年")
            print("  [d]eploy   - 部署新规则 (模拟提交 RIP)")
            print("  [a]udit    - 触发日落审查 (Sunset Review)")
            print("  [q]uit     - 退出模拟")
            
            cmd = input(f"\n{Color.BOLD}root@civilization-os:~# {Color.ENDC}").strip().lower()

            if cmd == 'n':
                typing_print(f"... Simulating Year {self.world.year + 1} ...")
                time.sleep(0.5)
                # 更新历史状态
                self.history_state = self.world.current_state
                # 演化
                self.world.evolve(years=1, active_regulations=self.engine.registry)
                
            elif cmd == 'd':
                self.deploy_wizard()
                
            elif cmd == 'a':
                today_date = datetime.date(self.world.year, 1, 1)
                self.engine.run_epoch_audit(today_date, self.world.current_state, self.history_state)
                input(f"\n{Color.BLUE}[按 Enter 继续]{Color.ENDC}")
                
            elif cmd == 'q':
                print("Shutting down...")
                break
            else:
                print("Unknown command.")

    def deploy_wizard(self):
        print(f"\n{Color.HEADER}>>> Deploy New Regulation (RIP) <<<{Color.ENDC}")
        rip_id = input("RIP ID (e.g., RIP-042): ")
        if not rip_id: return
        
        print("Target Metric?")
        print("1. RUI (提高资源效率)")
        print("2. CSI (提高信息共识)")
        print("3. FFI (增加未来选择)")
        choice = input("Select [1-3]: ")
        
        target_map = {'1': 'RUI', '2': 'CSI', '3': 'FFI'}
        target = target_map.get(choice, 'CSI')
        
        ttl = int(input("Initial TTL (years, default 3): ") or 3)
        
        reg = Regulation(
            id=rip_id,
            target_metric=target,
            creation_date=datetime.date(self.world.year, 1, 1),
            ttl_years=ttl
        )
        self.engine.register_regulation(reg)
        print(f"{Color.GREEN}Regulation {rip_id} deployed to blockchain ledger.{Color.ENDC}")
        time.sleep(1)

if __name__ == "__main__":
    cli = CivilizationCLI()
    cli.run()