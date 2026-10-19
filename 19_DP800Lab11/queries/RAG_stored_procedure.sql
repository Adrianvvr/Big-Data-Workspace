CREATE OR ALTER PROCEDURE dbo.AskProductQuestion
    @Question NVARCHAR(1000),
    @Answer NVARCHAR(MAX) OUTPUT
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @questionVector VECTOR(1536);
    DECLARE @context NVARCHAR(MAX);
    DECLARE @payload NVARCHAR(MAX);
    DECLARE @response NVARCHAR(MAX);
    DECLARE @returnValue INT;

    -- Step 1: Convert the question to an embedding
    SELECT @questionVector = AI_GENERATE_EMBEDDINGS(@Question USE MODEL my_embedding_model);

    -- Step 2: Retrieve relevant reviews using ANN vector search
    SET @context = (
        SELECT
            p.Name AS ProductName,
            p.ListPrice,
            pc.Name AS Category,
            r.Rating,
            r.ReviewTitle,
            r.ReviewText
        FROM VECTOR_SEARCH(
            TABLE = dbo.ProductReview AS r,
            COLUMN = ReviewVector,
            SIMILAR_TO = @questionVector,
            METRIC = 'cosine'
        ) AS vs
        INNER JOIN SalesLT.Product p 
            ON r.ProductID = p.ProductID
        INNER JOIN SalesLT.ProductCategory pc 
            ON p.ProductCategoryID = pc.ProductCategoryID
        FOR JSON PATH
    );

    -- Check if context was retrieved
    IF @context IS NULL
    BEGIN
        SET @Answer = 'No reviews found matching your query. Please try a different question.';
        RETURN;
    END

    -- Step 3: Build the augmented prompt
    SET @payload = JSON_OBJECT(
        'messages': JSON_ARRAY(
            JSON_OBJECT(
                'role': 'system', 
                'content': 'You are an Adventure Works product assistant. Follow these rules:
1. Answer only using the provided product reviews and data
2. Reference specific customer experiences from the reviews when relevant
3. Include star ratings to help the customer assess product quality
4. Keep responses under 150 words
5. Suggest related products when relevant'
            ),
            JSON_OBJECT(
                'role': 'user', 
                'content': 'Product reviews: ' + @context + CHAR(10) + CHAR(10) + 'Customer question: ' + @Question
            )
        ),
        'max_completion_tokens': CAST(500 AS INT)
    );

    -- Step 4: Call the model
    EXECUTE @returnValue = sp_invoke_external_rest_endpoint
        @url = N'https://adrianvivar-4389-resource.openai.azure.com/openai/deployments/gpt-5-mini/chat/completions?api-version=2024-10-21',
        @method = 'POST',
        @payload = @payload,
        @credential = [https://adrianvivar-4389-resource.openai.azure.com],
        @response = @response OUTPUT;

    -- Step 5: Extract the answer or handle errors (CON TRAMPA DE DEPURACIÓN)
    IF @returnValue = 0
    BEGIN
        SET @Answer = JSON_VALUE(@response, '$.result.choices[0].message.content');
        
        -- Si la respuesta es nula o vacía, volcamos toda la información de diagnóstico
        IF @Answer IS NULL OR LEN(LTRIM(RTRIM(@Answer))) = 0
        BEGIN
            SET @Answer = 'DEBUG - Respuesta vacía.' + CHAR(10) + 
                          'JSON de OpenAI: ' + @response + CHAR(10) + 
                          'Contexto enviado: ' + @context;
        END
    END
    ELSE IF @returnValue = 429
        SET @Answer = 'The service is currently busy. Please try again in a moment.';
    ELSE IF @returnValue IN (401, 403)
        SET @Answer = 'Authentication failed. Please check the credential configuration.';
    ELSE
        SET @Answer = 'Error HTTP ' + CAST(@returnValue AS NVARCHAR(10)) + ': ' + 
                      ISNULL(JSON_VALUE(@response, '$.result.error.message'), 'Unknown API error');
END;
GO


 DECLARE @response NVARCHAR(MAX);

 EXEC dbo.AskProductQuestion
     @Question = 'I ride before sunrise and after dark. What lights actually work well?',
     @Answer = @response OUTPUT;

 SELECT @response AS AssistantResponse;
 GO




  DECLARE @response NVARCHAR(MAX);

 EXEC dbo.AskProductQuestion
     @Question = 'How do I keep my bike maintained between shop visits?',
     @Answer = @response OUTPUT;

 SELECT @response AS AssistantResponse;
 GO



  DECLARE @response NVARCHAR(MAX);

 EXEC dbo.AskProductQuestion
     @Question = 'What are the most common problems or complaints people have with their bikes?',
     @Answer = @response OUTPUT;

 SELECT @response AS AssistantResponse;
 GO