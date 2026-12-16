pm.test("Статус-код 404 для несуществующего пользователя", function () {
    pm.response.to.have.status(404);
});

pm.test("Тело ответа - пустой JSON-объект", function () {
    pm.expect(Object.keys(pm.response.json()).length).to.eql(0);
});
