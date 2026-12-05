const forms = [];
function listForms() { return forms; }
function createForm(input) {
  const form = { id: forms.length + 1, title: String(input.title || 'Untitled'), fields: input.fields || [] };
  forms.push(form);
  return form;
}
module.exports = { listForms, createForm };
