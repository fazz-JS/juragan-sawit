#!/usr/bin/env python3
"""
🥷 Ninja Sawit (NS) v2.5.0 - Advanced OSINT Social Media Account Finder
Sherlock-inspired accuracy with modern features

Author: fazz-G
GitHub: https://github.com/fazz-G/Ninja-sawit-SW
License: MIT
"""

import requests
import json
import time
import os
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse
from datetime import datetime
from pathlib import Path
import random

class Colors:
    if os.name == 'nt':
        os.system('color')
    
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    CYAN = '\033[96m'
    GRAY = '\033[90m'
    MAGENTA = '\033[35m'
    
    @staticmethod
    def disable():
        for attr in dir(Colors):
            if not attr.startswith('_') and attr != 'disable':
                setattr(Colors, attr, '')


class NinjaSawit:
    def __init__(self, no_color=False):
        if no_color:
            Colors.disable()
            
        self.version = "2.5.0"
        self.banner = f"""{Colors.CYAN}
╔═══════════════════════════════════════════════════════╗
║                                                       ║
║          {Colors.BOLD}🥷 NINJA SAWIT (NS) v{self.version}{Colors.ENDC}{Colors.CYAN}               ║
║        Advanced OSINT Social Media Finder            ║
║                                                       ║
║  {Colors.OKGREEN}✓ Sherlock-Inspired Accuracy{Colors.CYAN}                      ║
║  {Colors.OKGREEN}✓ 65+ Verified Platforms{Colors.CYAN}                          ║
║  {Colors.OKGREEN}✓ Deep Content Validation{Colors.CYAN}                         ║
║  {Colors.OKGREEN}✓ Confidence Scoring System{Colors.CYAN}                       ║
║  {Colors.OKGREEN}✓ HTML/CSV/JSON Reports{Colors.CYAN}                           ║
║                                                       ║
╚═══════════════════════════════════════════════════════╝
{Colors.ENDC}"""
        
        self.platforms = self.load_platforms()
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        ]
        
        self.results = {
            'found_high': [],      # Confidence >= 90%
            'found_medium': [],    # Confidence 60-89%
            'found_low': [],       # Confidence 30-59%
            'suspended': [],
            'not_found': [],
            'error': []
        }
        
        self.stats = {
            'total_checked': 0,
            'start_time': None,
            'end_time': None
        }
    
    def load_platforms(self):
        """Load platforms dari platforms.json"""
        platforms_file = Path('platforms.json')
        
        if not platforms_file.exists():
            print(f"{Colors.FAIL}[!] platforms.json not found!{Colors.ENDC}")
            print(f"{Colors.WARNING}[!] Please ensure platforms.json is in the same directory{Colors.ENDC}")
            sys.exit(1)
        
        try:
            with open(platforms_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('platforms', {})
        except Exception as e:
            print(f"{Colors.FAIL}[!] Error loading platforms.json: {e}{Colors.ENDC}")
            sys.exit(1)
    
    def calculate_confidence(self, platform_data, response, exists):
        """Calculate confidence score based on Sherlock methodology"""
        confidence = 0
        
        if not exists:
            return 0
        
        reliability = platform_data.get('reliability', 'low')
        reliability_scores = {'high': 40, 'medium': 25, 'low': 10}
        confidence += reliability_scores.get(reliability, 10)
        
        # Check for error messages
        error_msg = platform_data.get('errorMsg', '')
        if error_msg and error_msg.lower() not in response.text.lower():
            confidence += 30
        
        # Check for exists messages
        exists_msg = platform_data.get('existsMsg', '')
        if exists_msg and exists_msg in response.text:
            confidence += 20
        
        # Check invalid keywords
        invalid_kw = platform_data.get('invalid_keywords', [])
        has_invalid = any(kw in response.text.lower() for kw in invalid_kw)
        if not has_invalid:
            confidence += 10
        else:
            confidence -= 20
        
        return min(max(confidence, 0), 100)
    
    def check_platform_sherlock(self, platform_name, platform_data, username):
        """Sherlock-style platform checking with deep validation"""
        try:
            url = platform_data['url'].format(username=username)
            headers = {'User-Agent': random.choice(self.user_agents)}
            
            response = requests.get(
                url,
                headers=headers,
                timeout=15,
                allow_redirects=True
            )
            
            # Status code check
            status_exists = response.status_code == 200
            
            # Content validation
            check_type = platform_data.get('check_type', 'status_code')
            
            if check_type == 'content':
                error_msg = platform_data.get('errorMsg', '')
                invalid_keywords = platform_data.get('invalid_keywords', [])
                
                content_lower = response.text.lower()
                
                # Check for error messages
                has_error = error_msg.lower() in content_lower if error_msg else False
                
                # Check for invalid keywords (login, suspended, etc)
                has_invalid = any(kw in content_lower for kw in invalid_keywords)
                
                # Check for redirect to login
                is_login_redirect = 'login' in response.url.lower()
                
                if has_error or has_invalid or is_login_redirect:
                    status_exists = False
            
            # Determine status
            if not status_exists:
                status = 'NOT_FOUND'
                confidence = 0
            elif 'suspend' in response.text.lower() or 'banned' in response.text.lower():
                status = 'SUSPENDED'
                confidence = 85
            else:
                confidence = self.calculate_confidence(platform_data, response, True)
                
                if confidence >= 90:
                    status = 'FOUND_HIGH'
                elif confidence >= 60:
                    status = 'FOUND_MEDIUM'
                elif confidence >= 30:
                    status = 'FOUND_LOW'
                else:
                    status = 'NOT_FOUND'
                    confidence = 0
            
            return {
                'platform': platform_name,
                'url': url,
                'status': status,
                'confidence': confidence,
                'status_code': response.status_code,
                'category': platform_data.get('category', 'other'),
                'reliability': platform_data.get('reliability', 'low')
            }
            
        except requests.Timeout:
            return {
                'platform': platform_name,
                'url': url if 'url' in locals() else 'N/A',
                'status': 'ERROR',
                'error': 'Timeout',
                'category': platform_data.get('category', 'other')
            }
        except requests.RequestException as e:
            return {
                'platform': platform_name,
                'url': url if 'url' in locals() else 'N/A',
                'status': 'ERROR',
                'error': str(e)[:50],
                'category': platform_data.get('category', 'other')
            }
    
    def generate_fuzzy_usernames(self, username, level='medium'):
        """Generate username variations"""
        variations = {username}
        
        if level in ['medium', 'high']:
            variations.update([
                f"{username}_",
                f"_{username}",
                f"{username}.",
                f".{username}",
                f"real_{username}",
                f"{username}_official",
                f"official_{username}",
            ])
        
        if level == 'high':
            variations.update([
                f"{username}123",
                f"{username}1",
                f"{username}_1",
                f"the_{username}",
                f"{username}_real",
                f"{username}.official",
                f"{username}__",
            ])
        
        return sorted(list(variations))
    
    def filter_platforms(self, platforms_filter=None, exclude=None, category=None, reliability=None, mode='quick'):
        """Filter platforms based on criteria"""
        selected = self.platforms.copy()
        
        # Mode filtering
        if mode == 'quick':
            popular = ['Instagram', 'Facebook', 'TikTok', 'Twitter/X', 'GitHub', 
                      'YouTube', 'LinkedIn', 'Reddit', 'Telegram', 'Twitter/X']
            selected = {k: v for k, v in selected.items() if k in popular}
        elif mode == 'sherlock':
            # Hanya platform dengan reliability high
            selected = {k: v for k, v in selected.items() if v.get('reliability') == 'high'}
        
        # Custom platform selection
        if platforms_filter:
            platforms_lower = [p.lower() for p in platforms_filter]
            selected = {k: v for k, v in selected.items() if k.lower() in platforms_lower}
        
        # Exclude platforms
        if exclude:
            exclude_lower = [p.lower() for p in exclude]
            selected = {k: v for k, v in selected.items() if k.lower() not in exclude_lower}
        
        # Category filter
        if category:
            selected = {k: v for k, v in selected.items() if v.get('category') == category}
        
        # Reliability filter
        if reliability:
            selected = {k: v for k, v in selected.items() if v.get('reliability') == reliability}
        
        return selected
    
    def search_username(self, username, **kwargs):
        """Main search function"""
        self.stats['start_time'] = time.time()
        
        # Get filtered platforms
        selected_platforms = self.filter_platforms(
            platforms_filter=kwargs.get('platforms'),
            exclude=kwargs.get('exclude'),
            category=kwargs.get('category'),
            reliability=kwargs.get('reliability'),
            mode=kwargs.get('mode', 'quick')
        )
        
        if not selected_platforms:
            print(f"{Colors.FAIL}[!] No platforms selected after filtering!{Colors.ENDC}")
            return
        
        # Generate usernames
        usernames = self.generate_fuzzy_usernames(
            username,
            kwargs.get('fuzzy_level', 'none') if kwargs.get('fuzzy') else 'none'
        )
        
        if len(usernames) > 1:
            print(f"\n{Colors.CYAN}[*] Fuzzy Mode: Testing {len(usernames)} variations{Colors.ENDC}")
            if kwargs.get('verbose'):
                print(f"{Colors.GRAY}    Variations: {', '.join(list(usernames)[:5])}...{Colors.ENDC}")
        
        print(f"\n{Colors.OKBLUE}[*] Target: {Colors.BOLD}{username}{Colors.ENDC}")
        print(f"{Colors.OKBLUE}[*] Mode: {Colors.BOLD}{kwargs.get('mode', 'quick').upper()}{Colors.ENDC}")
        print(f"{Colors.OKBLUE}[*] Platforms: {Colors.BOLD}{len(selected_platforms)}{Colors.ENDC}")
        print(f"{Colors.OKBLUE}[*] Total checks: {Colors.BOLD}{len(selected_platforms) * len(usernames)}{Colors.ENDC}\n")
        
        total_checks = len(selected_platforms) * len(usernames)
        checked = 0
        
        with ThreadPoolExecutor(max_workers=kwargs.get('workers', 10)) as executor:
            for test_username in usernames:
                if test_username != username:
                    print(f"{Colors.GRAY}[~] Testing variation: {test_username}{Colors.ENDC}")
                
                futures = {
                    executor.submit(
                        self.check_platform_sherlock,
                        platform,
                        data,
                        test_username
                    ): platform
                    for platform, data in selected_platforms.items()
                }
                
                for future in as_completed(futures):
                    result = future.result()
                    checked += 1
                    self.stats['total_checked'] = checked
                    
                    # Progress
                    progress = (checked / total_checks) * 100
                    
                    # Categorize results
                    if result['status'] == 'FOUND_HIGH':
                        self.results['found_high'].append(result)
                        print(f"{Colors.OKGREEN}[✔] {result['platform']:20s} ({result['confidence']}%) : {result['url']}{Colors.ENDC}")
                    elif result['status'] == 'FOUND_MEDIUM':
                        self.results['found_medium'].append(result)
                        print(f"{Colors.OKGREEN}[✔] {result['platform']:20s} ({result['confidence']}%) : {result['url']}{Colors.ENDC}")
                    elif result['status'] == 'FOUND_LOW':
                        self.results['found_low'].append(result)
                        print(f"{Colors.WARNING}[~] {result['platform']:20s} ({result['confidence']}%) : {result['url']}{Colors.ENDC}")
                    elif result['status'] == 'SUSPENDED':
                        self.results['suspended'].append(result)
                        print(f"{Colors.WARNING}[⚠] {result['platform']:20s} : SUSPENDED{Colors.ENDC}")
                    elif result['status'] == 'ERROR':
                        self.results['error'].append(result)
                        if kwargs.get('verbose'):
                            print(f"{Colors.WARNING}[!] {result['platform']:20s} : Error - {result.get('error', 'Unknown')}{Colors.ENDC}")
                    else:
                        self.results['not_found'].append(result)
                        if kwargs.get('verbose'):
                            print(f"{Colors.FAIL}[✖] {result['platform']:20s} : Not found{Colors.ENDC}")
        
        self.stats['end_time'] = time.time()
    
    def print_summary(self):
        """Print detailed summary"""
        elapsed = self.stats['end_time'] - self.stats['start_time']
        
        total_found = len(self.results['found_high']) + len(self.results['found_medium']) + len(self.results['found_low'])
        
        print(f"\n{Colors.BOLD}{'='*65}{Colors.ENDC}")
        print(f"{Colors.BOLD}{Colors.HEADER}                      SCAN SUMMARY{Colors.ENDC}")
        print(f"{Colors.BOLD}{'='*65}{Colors.ENDC}")
        print(f"{Colors.OKGREEN}✔ High Confidence (90-100%)   : {len(self.results['found_high'])} accounts{Colors.ENDC}")
        print(f"{Colors.OKGREEN}✔ Medium Confidence (60-89%)  : {len(self.results['found_medium'])} accounts{Colors.ENDC}")
        print(f"{Colors.WARNING}~ Low Confidence (30-59%)     : {len(self.results['found_low'])} accounts{Colors.ENDC}")
        print(f"{Colors.WARNING}⚠ Suspended/Banned            : {len(self.results['suspended'])} accounts{Colors.ENDC}")
        print(f"{Colors.FAIL}✖ Not Found                   : {len(self.results['not_found'])} platforms{Colors.ENDC}")
        print(f"{Colors.GRAY}! Errors                      : {len(self.results['error'])} platforms{Colors.ENDC}")
        print(f"{Colors.CYAN}⏱ Time Elapsed                : {elapsed:.2f}s{Colors.ENDC}")
        print(f"{Colors.CYAN}📊 Checks Performed            : {self.stats['total_checked']}{Colors.ENDC}")
        
        if total_found > 0:
            print(f"\n{Colors.BOLD}{Colors.OKGREEN}[HIGH CONFIDENCE RESULTS]{Colors.ENDC}")
            for result in self.results['found_high']:
                print(f"  {Colors.OKGREEN}✓ {result['platform']:18s} ({result['confidence']}%) - {result['url']}{Colors.ENDC}")
            
            if self.results['found_medium']:
                print(f"\n{Colors.BOLD}{Colors.OKGREEN}[MEDIUM CONFIDENCE RESULTS]{Colors.ENDC}")
                for result in self.results['found_medium']:
                    print(f"  {Colors.OKGREEN}✓ {result['platform']:18s} ({result['confidence']}%) - {result['url']}{Colors.ENDC}")
    
    def save_html_report(self, filename, username):
        """Generate professional HTML report"""
        total_found = len(self.results['found_high']) + len(self.results['found_medium']) + len(self.results['found_low'])
        elapsed = self.stats['end_time'] - self.stats['start_time']
        
        html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Ninja Sawit Report - {username}</title>
    <style>
        body {{ font-family: 'Segoe UI', system-ui, sans-serif; background: #0a0e27; color: #e0e0e0; margin: 0; padding: 20px; }}
        .container {{ max-width: 1400px; margin: 0 auto; background: #1a1f3a; border-radius: 12px; padding: 30px; box-shadow: 0 8px 32px rgba(0,0,0,0.3); }}
        h1 {{ color: #00d9ff; text-align: center; margin-bottom: 10px; }}
        .subtitle {{ text-align: center; color: #888; margin-bottom: 30px; }}
        .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin: 30px 0; }}
        .stat-card {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 20px; border-radius: 8px; text-align: center; }}
        .stat-number {{ font-size: 32px; font-weight: bold; color: #fff; }}
        .stat-label {{ color: #e0e0ff; margin-top: 5px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        th {{ background: #2d3561; padding: 15px; text-align: left; font-weight: 600; border-bottom: 2px solid #00d9ff; }}
        td {{ padding: 12px; border-bottom: 1px solid #2d3561; }}
        .high {{ color: #00ff88; }}
        .medium {{ color: #ffd700; }}
        .low {{ color: #ff9500; }}
        .suspended {{ color: #ff6b6b; }}
        .badge {{ display: inline-block; padding: 4px 12px; border-radius: 12px; font-size: 12px; font-weight: bold; }}
        .badge-high {{ background: #00ff8820; color: #00ff88; }}
        .badge-medium {{ background: #ffd70020; color: #ffd700; }}
        .badge-low {{ background: #ff950020; color: #ff9500; }}
        a {{ color: #00d9ff; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🥷 Ninja Sawit OSINT Report</h1>
        <div class="subtitle">Target: <strong>{username}</strong> | Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Version: {self.version}</div>
        
        <div class="stats">
            <div class="stat-card">
                <div class="stat-number">{total_found}</div>
                <div class="stat-label">Total Found</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{len(self.results['found_high'])}</div>
                <div class="stat-label">High Confidence</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{self.stats['total_checked']}</div>
                <div class="stat-label">Checks Performed</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{elapsed:.1f}s</div>
                <div class="stat-label">Time Elapsed</div>
            </div>
        </div>
        
        <table>
            <thead>
                <tr>
                    <th>Platform</th>
                    <th>Confidence</th>
                    <th>Category</th>
                    <th>URL</th>
                </tr>
            </thead>
            <tbody>
"""
        
        for result in self.results['found_high']:
            html += f"""
                <tr>
                    <td class="high">✓ {result['platform']}</td>
                    <td><span class="badge badge-high">{result['confidence']}%</span></td>
                    <td>{result['category'].title()}</td>
                    <td><a href="{result['url']}" target="_blank">{result['url']}</a></td>
                </tr>
"""
        
        for result in self.results['found_medium']:
            html += f"""
                <tr>
                    <td class="medium">✓ {result['platform']}</td>
                    <td><span class="badge badge-medium">{result['confidence']}%</span></td>
                    <td>{result['category'].title()}</td>
                    <td><a href="{result['url']}" target="_blank">{result['url']}</a></td>
                </tr>
"""
        
        html += """
            </tbody>
        </table>
    </div>
</body>
</html>
"""
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(html)
            print(f"{Colors.OKGREEN}[✓] HTML report: {filename}{Colors.ENDC}")
        except Exception as e:
            print(f"{Colors.FAIL}[!] HTML error: {e}{Colors.ENDC}")
    
    def save_json_report(self, filename, username):
        """Save JSON report"""
        data = {
            'metadata': {
                'username': username,
                'timestamp': datetime.now().isoformat(),
                'version': self.version,
                'elapsed_time': self.stats['end_time'] - self.stats['start_time'],
                'total_checked': self.stats['total_checked']
            },
            'results': self.results,
            'summary': {
                'high_confidence': len(self.results['found_high']),
                'medium_confidence': len(self.results['found_medium']),
                'low_confidence': len(self.results['found_low']),
                'suspended': len(self.results['suspended']),
                'not_found': len(self.results['not_found']),
                'errors': len(self.results['error'])
            }
        }
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print(f"{Colors.OKGREEN}[✓] JSON report: {filename}{Colors.ENDC}")
        except Exception as e:
            print(f"{Colors.FAIL}[!] JSON error: {e}{Colors.ENDC}")
    
    def run(self, username, **kwargs):
        """Run the tool"""
        print(self.banner)
        print(f"{Colors.GRAY}{'─' * 60}{Colors.ENDC}")
        print(f"{Colors.MAGENTA}⚠️  OSINT DISCLAIMER{Colors.ENDC}")
        print(f"{Colors.GRAY}This tool is for educational and legal OSINT purposes only.{Colors.ENDC}")
        print(f"{Colors.GRAY}Users are responsible for compliance with applicable laws.{Colors.ENDC}")
        print(f"{Colors.GRAY}{'─' * 60}{Colors.ENDC}")
        
        self.search_username(username, **kwargs)
        self.print_summary()
        
        if kwargs.get('html'):
            self.save_html_report(kwargs['html'], username)
        if kwargs.get('json'):
            self.save_json_report(kwargs['json'], username)


def main():
    parser = argparse.ArgumentParser(
        description='🥷 Ninja Sawit v2.5.0 - Sherlock-Inspired OSINT Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Quick scan (popular platforms)
  python NinjaSawit.py -u fazz-code
  
  # Sherlock mode (high accuracy)
  python NinjaSawit.py -u fazz-code --mode sherlock
  
  # Deep scan with fuzzy search
  python NinjaSawit.py -u fazz --mode deep --fuzzy --fuzzy-level high
  
  # Select specific platforms
  python NinjaSawit.py -u fazz --platform instagram,github,twitter
  
  # Filter by category
  python NinjaSawit.py -u fazz --category developer
  
  # Generate reports
  python NinjaSawit.py -u fazz --html report.html --json data.json

Modes:
  quick    : Popular platforms only (fast)
  deep     : All platforms (comprehensive)
  sherlock : High-reliability platforms only (accurate)

Categories:
  social, developer, gaming, content, creative, professional, forum, chat

Reliability Levels:
  high, medium, low
        '''
    )
    
    parser.add_argument('-u', '--username', required=True, help='Target username')
    parser.add_argument('--platform', help='Comma-separated platforms')
    parser.add_argument('--exclude', help='Comma-separated platforms to exclude')
    parser.add_argument('--category', help='Filter by category')
    parser.add_argument('--reliability', choices=['high', 'medium', 'low'], help='Filter by reliability')
    parser.add_argument('--mode', choices=['quick', 'deep', 'sherlock'], default='quick', help='Scan mode')
    parser.add_argument('--fuzzy', action='store_true', help='Enable fuzzy search')
    parser.add_argument('--fuzzy-level', choices=['medium', 'high'], default='medium', help='Fuzzy intensity')
    parser.add_argument('-w', '--workers', type=int, default=10, help='Concurrent threads')
    parser.add_argument('--html', help='HTML report filename')
    parser.add_argument('--json', help='JSON report filename')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    parser.add_argument('--no-color', action='store_true', help='Disable colors')
    parser.add_argument('--version', action='version', version=f'Ninja Sawit v2.5.0')
    
    args = parser.parse_args()
    
    try:
        ns = NinjaSawit(no_color=args.no_color)
        ns.run(args.username, **vars(args))
    except KeyboardInterrupt:
        print(f"\n{Colors.WARNING}[!] Interrupted by user{Colors.ENDC}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.FAIL}[!] Fatal error: {e}{Colors.ENDC}")
        sys.exit(1)


if __name__ == '__main__':
    main()