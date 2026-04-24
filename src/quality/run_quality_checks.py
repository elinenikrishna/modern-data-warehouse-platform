import json
from datetime import datetime
from src.config.settings import WAREHOUSE_DB, REPORT_DIR
from src.utils.db import get_connection
from src.utils.logger import get_logger
from src.quality.rules import QUALITY_RULES
logger=get_logger(__name__)
def run_quality_checks():
    REPORT_DIR.mkdir(exist_ok=True); conn=get_connection(WAREHOUSE_DB); results=[]
    for rule in QUALITY_RULES:
        failed=int(conn.execute(rule['sql']).fetchone()[0]); status='PASS' if failed==0 else 'FAIL'
        results.append({'rule_name':rule['rule_name'],'severity':rule['severity'],'failed_count':failed,'status':status}); logger.info('Quality %s %s %s',rule['rule_name'],status,failed)
    (REPORT_DIR/'data_quality_report.json').write_text(json.dumps({'generated_at':datetime.utcnow().isoformat(),'results':results}, indent=2)); conn.close()
if __name__=='__main__': run_quality_checks()
