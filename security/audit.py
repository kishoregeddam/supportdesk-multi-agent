import json,logging,time
logger=logging.getLogger("supportdesk.audit")
def audit(event,**fields): logger.info(json.dumps({"event":event,"timestamp":time.time(),**fields},sort_keys=True))
