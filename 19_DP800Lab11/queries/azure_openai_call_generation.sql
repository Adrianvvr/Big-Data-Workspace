DECLARE @userQuestion NVARCHAR(1000) = 'Which tires last the longest and resist punctures?';
DECLARE @questionVector VECTOR(1536);
DECLARE @context NVARCHAR(MAX);
DECLARE @payload NVARCHAR(MAX);
DECLARE @response NVARCHAR(MAX);
DECLARE @returnValue INT;

-- Step 1: Convert the question to an embedding
SELECT @questionVector = AI_GENERATE_EMBEDDINGS(@userQuestion USE MODEL my_embedding_model);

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

-- Step 3: Build augmented prompt (ELIMINADO el parámetro temperature)
SET @payload = JSON_OBJECT(
    'messages': JSON_ARRAY(
        JSON_OBJECT(
            'role': 'system', 
            'content': 'You are an Adventure Works product assistant. Answer questions using only the provided product reviews and data. Mention specific customer experiences from the reviews when relevant. Be concise and helpful. If the data does not contain enough information, say so.'
        ),
        JSON_OBJECT(
            'role': 'user', 
            'content': 'Product reviews: ' + ISNULL(@context, '[]') + CHAR(10) + CHAR(10) + 'Customer question: ' + @userQuestion
        )
    ),
    'max_completion_tokens': CAST(500 AS INT)
);

-- Step 4: Call Azure OpenAI 
EXECUTE @returnValue = sp_invoke_external_rest_endpoint
    @url = N'https://adrianvivar-4389-resource.openai.azure.com/openai/deployments/gpt-5-mini/chat/completions?api-version=2024-10-21',
    @method = 'POST',
    @payload = @payload,
    @credential = [https://adrianvivar-4389-resource.openai.azure.com],
    @response = @response OUTPUT;

-- Step 5: Extract and display the answer (Modificado para depuración)
IF @returnValue = 0
BEGIN
    SELECT 
        JSON_VALUE(@response, '$.result.choices[0].message.content') AS AssistantResponse,
        @response AS RespuestaCompletaJSON, -- Muestra todo el JSON devuelto por OpenAI
        @context AS ContextoEncontrado;     -- Muestra si la búsqueda vectorial encontró reseñas
END
ELSE
BEGIN
    SELECT 
        @returnValue AS HttpStatus,
        JSON_VALUE(@response, '$.result.error.message') AS OpenAIErrMsg,
        @response AS RespuestaCompletaJSON;
END
GO