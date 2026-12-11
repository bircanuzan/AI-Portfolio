function buildReviewQueue() { writeReviewQueue(new Date()); }
function demoReviewQueue() { writeReviewQueue(new Date(2026, 11, 11, 12)); }
function writeReviewQueue(asOf) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const source = ss.getSheetByName('Cases');
  if (!source) throw new Error('Import cases.csv as Cases first.');
  const tz = ss.getSpreadsheetTimeZone();
  const today = Utilities.formatDate(asOf, tz, 'yyyy-MM-dd');
  const rows = source.getDataRange().getValues();
  const output = [['Case ID', 'Task', 'Owner', 'Due', 'Status', 'Approval', 'Exception']];
  rows.slice(1).forEach(([id, type, task, due, status, owner, approval]) => {
    if (!id) return;
    const flags = [];
    const date = due instanceof Date && !isNaN(due) ? Utilities.formatDate(due, tz, 'yyyy-MM-dd') : String(due || '');
    const valid = /^\d{4}-\d{2}-\d{2}$/.test(date) && !isNaN(Date.parse(date)) && new Date(date+'T00:00:00Z').toISOString().slice(0,10) === date;
    if (!valid) flags.push('Missing or invalid due date');
    if (status === 'Blocked') flags.push('Blocked');
    if (status !== 'Closed' && valid && date < today) flags.push('Overdue');
    if (status === 'Closed' && approval !== 'Approved') flags.push('Closure without approval');
    if (!['Open','Blocked','Closed'].includes(status)) flags.push('Invalid status');
    if (!['Pending','Approved'].includes(approval)) flags.push('Invalid approval');
    if (!owner) flags.push('Missing owner');
    if (flags.length) output.push([id, task, owner, date, status, approval, flags.join('; ')]);
  });
  const report = ss.getSheetByName('Review Queue') || ss.insertSheet('Review Queue');
  report.clearContents();
  report.getRange(1, 1, output.length, output[0].length).setValues(output);
  report.setFrozenRows(1);
}
